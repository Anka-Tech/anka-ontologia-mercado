import unicodedata
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

from anka_ontologia_mercado.dataset import Dataset
from anka_ontologia_mercado.models import Concept, Mapping, Relation
from anka_ontologia_mercado.responses import ConceptRef, Coverage, RelationView, SchemeCoverage
from anka_ontologia_mercado.visibility import is_current_concept, is_current_relation

DOMAIN = "Brazilian financial market"
LANGUAGE = "pt-BR"

_INSTANCE_OF = "e_instancia_de"
_BROADER = "broader"
_NOT_INHERITED = frozenset(
    {
        _INSTANCE_OF,
        _BROADER,
        "narrower",
        "related",
        "exactMatch",
        "closeMatch",
        "broadMatch",
        "relatedMatch",
    }
)
_EQUAL, _PREFIX, _CONTAINS = range(3)

Direction = Literal["out", "in"]


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    unmarked = "".join(char for char in decomposed if not unicodedata.combining(char))
    return " ".join(unmarked.casefold().split())


@dataclass(frozen=True)
class SearchMatches:
    matches: tuple[Concept, ...]
    omitted: int


@dataclass(frozen=True)
class Resolved:
    concept: Concept


@dataclass(frozen=True)
class Ambiguous:
    candidates: tuple[Concept, ...]
    omitted: int


@dataclass(frozen=True)
class NotFound:
    omitted: int


@dataclass(frozen=True)
class RelationSlice:
    items: tuple[RelationView, ...]
    omitted: int


class ConceptIndex:
    def __init__(self, dataset: Dataset) -> None:
        self.dataset = dataset
        self._labels = {
            concept.id: tuple(normalize(label) for label in (concept.prefLabel, *concept.altLabels))
            for concept in dataset.concepts.values()
        }
        self._outgoing: defaultdict[str, list[Relation]] = defaultdict(list)
        self._incoming: defaultdict[str, list[Relation]] = defaultdict(list)
        for relation in dataset.relations:
            self._outgoing[relation.subject].append(relation)
            self._incoming[relation.object].append(relation)

    def search(self, query: str, include_history: bool) -> SearchMatches:
        wanted = normalize(query)
        if not wanted:
            return SearchMatches(matches=(), omitted=0)
        ranked: list[tuple[int, str, str, Concept]] = []
        for concept in self.dataset.concepts.values():
            ranks = [_rank(label, wanted) for label in self._labels[concept.id] if wanted in label]
            if ranks:
                ranked.append((min(ranks), normalize(concept.prefLabel), concept.id, concept))
        found = [entry[-1] for entry in sorted(ranked, key=lambda entry: entry[:3])]
        visible = tuple(concept for concept in found if include_history or is_current_concept(concept))
        return SearchMatches(matches=visible, omitted=len(found) - len(visible))

    def resolve(self, ref: str, include_history: bool) -> Resolved | Ambiguous | NotFound:
        by_id = self.dataset.concepts.get(ref)
        if by_id is not None:
            return Resolved(by_id)
        wanted = normalize(ref)
        matched = sorted(
            (concept for concept in self.dataset.concepts.values() if wanted in self._labels[concept.id]),
            key=lambda concept: (normalize(concept.prefLabel), concept.id),
        )
        visible = tuple(concept for concept in matched if include_history or is_current_concept(concept))
        omitted = len(matched) - len(visible)
        if len(visible) == 1:
            return Resolved(visible[0])
        return Ambiguous(visible, omitted) if visible else NotFound(omitted)

    def mappings(self, concept_id: str) -> tuple[Mapping, ...]:
        return tuple(mapping for mapping in self.dataset.mappings if mapping.subject == concept_id)

    def inverse_of(self, predicate: str) -> str | None:
        declared = self.dataset.predicates.get(predicate)
        return None if declared is None else declared.inverse

    def outgoing(self, concept_id: str, include_history: bool) -> RelationSlice:
        return self._slice(self._outgoing.get(concept_id, []), "out", include_history)

    def incoming(self, concept_id: str, include_history: bool) -> RelationSlice:
        return self._slice(self._incoming.get(concept_id, []), "in", include_history)

    def inherited(self, concept_id: str, include_history: bool) -> RelationSlice:
        every = self._nearest_inherited(concept_id, include_history=True)
        reached = every if include_history else self._nearest_inherited(concept_id, include_history=False)
        views = [
            self._view(relation, "out", inherited_from=relation.subject)
            for relation in reached
            if include_history or self._is_current(relation, "out")
        ]
        return RelationSlice(items=_ordered(views), omitted=len(every) - len(views))

    def coverage(self) -> Coverage:
        counts = Counter(
            concept.scheme for concept in self.dataset.concepts.values() if is_current_concept(concept)
        )
        return Coverage(
            domain=DOMAIN,
            language=LANGUAGE,
            schemes=tuple(
                SchemeCoverage(id=scheme.id, count=counts[scheme.id]) for scheme in self.dataset.schemes
            ),
        )

    def _slice(self, relations: Sequence[Relation], direction: Direction, include_history: bool) -> RelationSlice:
        views = [
            self._view(relation, direction)
            for relation in relations
            if include_history or self._is_current(relation, direction)
        ]
        return RelationSlice(items=_ordered(views), omitted=len(relations) - len(views))

    def _other_end(self, relation: Relation, direction: Direction) -> Concept:
        return self.dataset.concepts[relation.object if direction == "out" else relation.subject]

    def _is_current(self, relation: Relation, direction: Direction) -> bool:
        return is_current_relation(relation, self._other_end(relation, direction))

    def _view(self, relation: Relation, direction: Direction, inherited_from: str | None = None) -> RelationView:
        return RelationView(
            direction=direction,
            predicate=relation.predicate,
            inverse_predicate=self.inverse_of(relation.predicate),
            other=ConceptRef.from_concept(self._other_end(relation, direction)),
            confidence=relation.confidence,
            sources=relation.sources,
            historical=relation.historical,
            valid_from=relation.valid_from,
            valid_until=relation.valid_until,
            inherited_from=inherited_from,
        )

    def _parents(self, concept_id: str, include_history: bool) -> set[str]:
        return {
            relation.object
            for relation in self._outgoing.get(concept_id, [])
            if self._is_hierarchy_link(relation) and (include_history or self._is_current(relation, "out"))
        }

    def _is_hierarchy_link(self, relation: Relation) -> bool:
        if relation.predicate == _INSTANCE_OF:
            return True
        scheme = self.dataset.concepts[relation.subject].scheme
        same_scheme = scheme is not None and scheme == self.dataset.concepts[relation.object].scheme
        return relation.predicate == _BROADER and same_scheme

    # Escolhe o ancestral mais próximo antes de filtrar visibilidade; não filtre dentro deste laço.
    def _nearest_inherited(self, concept_id: str, include_history: bool) -> list[Relation]:
        own = {(relation.predicate, relation.object) for relation in self._outgoing.get(concept_id, [])}
        chosen: dict[tuple[str, str], Relation] = {}
        visited = {concept_id}
        generation = self._parents(concept_id, include_history) - visited
        while generation:
            visited |= generation
            candidates = [
                relation
                for ancestor in sorted(generation)
                for relation in self._outgoing.get(ancestor, [])
                if relation.predicate not in _NOT_INHERITED
            ]
            candidates.sort(key=lambda relation: not self._is_current(relation, "out"))
            for relation in candidates:
                key = (relation.predicate, relation.object)
                if key not in own:
                    chosen.setdefault(key, relation)
            parents = (self._parents(ancestor, include_history) for ancestor in generation)
            generation = set().union(*parents) - visited
        return list(chosen.values())


def _ordered(views: list[RelationView]) -> tuple[RelationView, ...]:
    return tuple(
        sorted(views, key=lambda view: (view.predicate, normalize(view.other.prefLabel), view.other.id))
    )


def _rank(label: str, wanted: str) -> int:
    if label == wanted:
        return _EQUAL
    return _PREFIX if label.startswith(wanted) else _CONTAINS
