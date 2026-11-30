from dataclasses import dataclass
from typing import Literal

from anka_ontologia_mercado.index import ConceptIndex, normalize
from anka_ontologia_mercado.responses import RelationView

QueryDirection = Literal["out", "in", "both"]


@dataclass(frozen=True)
class RelationPage:
    items: tuple[RelationView, ...]
    total: int
    next_offset: int | None
    omitted: int


def query_relations(
    index: ConceptIndex,
    concept_id: str,
    direction: QueryDirection,
    predicate: str | None,
    limit: int,
    offset: int,
    include_history: bool,
) -> RelationPage:
    shown = _matching(index, concept_id, direction, predicate, include_history)
    every = _matching(index, concept_id, direction, predicate, include_history=True)
    end = offset + limit
    return RelationPage(
        items=shown[offset:end],
        total=len(shown),
        next_offset=end if end < len(shown) else None,
        omitted=len(every) - len(shown),
    )


def _matching(
    index: ConceptIndex,
    concept_id: str,
    direction: QueryDirection,
    predicate: str | None,
    include_history: bool,
) -> tuple[RelationView, ...]:
    views: list[RelationView] = []
    if direction != "in":
        views.extend(index.outgoing(concept_id, include_history).items)
    if direction != "out":
        views.extend(index.incoming(concept_id, include_history).items)
    return tuple(
        sorted(
            (view for view in views if predicate is None or view.predicate == predicate),
            key=lambda view: (view.predicate, normalize(view.other.prefLabel), view.other.id),
        )
    )
