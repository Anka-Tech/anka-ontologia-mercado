import threading
from collections import Counter
from typing import Annotated, get_args

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import __version__, usage
from anka_ontologia_mercado.index import ConceptIndex
from anka_ontologia_mercado.models import ConceptKind, Meta, Predicate, Relation, Scheme
from anka_ontologia_mercado.server import SERVER_NAME
from anka_ontologia_mercado.update_check import LatestVersion, compare_versions
from anka_ontologia_mercado.visibility import is_current_concept, is_current_relation

NAME = "get_dataset_info"
TITLE = "Get dataset information"
DESCRIPTION = (
    "What this knowledge base about the Brazilian financial market covers and how to read it: data, "
    "schema and rules versions, license, credit, the concept schemes and kinds with their concept counts, "
    "and the catalog of relation types with their meaning, inverse and number of relations. The current "
    "and total numbers of concepts always come together; the counts per scheme, kind and relation type "
    "cover current items, or every item with include_history. `last_release_changes` says how many changes "
    "the latest release brought (the details are in `list_changes`), or is null when there is no registry. "
    "`package_update` is set when a newer version of this package exists on PyPI (only the local stdio "
    "server checks, once per session) and says how to update; it is null otherwise. "
    "The content is written in Brazilian Portuguese."
)
CREDIT = "Anka Ontologia de Mercado, Anka Tech, licença CC BY 4.0"
# Mantenha igual a `index.ConceptIndex._is_hierarchy_link`.
HIERARCHICAL_PREDICATES = frozenset({"broader", "e_instancia_de"})


class DatasetDescription(Meta):
    name: str
    credit: str


class SchemeEntry(Scheme):
    concepts: int


class PredicateEntry(Predicate):
    hierarchical: bool = Field(
        description=(
            "Whether the server inherits relations through this relation type "
            "(`broader` only within the same scheme)."
        )
    )
    relations: int


class LastReleaseChanges(BaseModel):
    data_version: str
    previous_version: str | None
    total: int
    counts: dict[str, int]


class PackageUpdate(BaseModel):
    installed: str = Field(description="Version of the package running this server.")
    latest: str = Field(description="Newest version of the package on PyPI.")
    message: str = Field(description="How to update, as a short text.")


class DatasetInfoResponse(BaseModel):
    dataset: DatasetDescription
    server_version: str
    concepts_current: int
    concepts_total: int
    schemes: tuple[SchemeEntry, ...]
    kinds: dict[ConceptKind, int]
    predicates: tuple[PredicateEntry, ...]
    last_release_changes: LastReleaseChanges | None
    package_update: PackageUpdate | None = Field(
        default=None,
        description="Set when PyPI has a newer version of this package than the installed one; otherwise null.",
    )


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    described = {include_history: _describe(index, include_history) for include_history in (False, True)}
    package_update = _Once(latest_version)

    def get_dataset_info(
        include_history: Annotated[
            bool,
            Field(description="Whether retired concepts, revoked norms and historical relations are counted."),
        ] = False,
    ) -> DatasetInfoResponse:
        return described[include_history].model_copy(update={"package_update": package_update()})

    server.add_tool(
        usage.measured(NAME, get_dataset_info),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(title=TITLE, read_only_hint=True, open_world_hint=False),
    )


class _Once:
    def __init__(self, latest_version: LatestVersion | None) -> None:
        self._latest_version = latest_version
        self._lock = threading.Lock()
        self._asked = False
        self._update: PackageUpdate | None = None

    def __call__(self) -> PackageUpdate | None:
        with self._lock:
            if not self._asked and self._latest_version is not None:
                self._update = _newer_than_installed(self._latest_version)
            self._asked = True
            return self._update


def _newer_than_installed(latest_version: LatestVersion) -> PackageUpdate | None:
    try:
        latest = latest_version()
        if compare_versions(latest, __version__) <= 0:
            return None
    except (OSError, ValueError):
        return None
    return PackageUpdate(
        installed=__version__,
        latest=latest,
        message=f"Version {latest} of this package is available (installed: {__version__}). "
        "Update with: uvx anka-ontologia-mercado@latest",
    )


def _describe(index: ConceptIndex, include_history: bool) -> DatasetInfoResponse:
    dataset = DatasetDescription.model_validate(
        {**dict(index.dataset.meta), "name": SERVER_NAME, "credit": CREDIT}
    )
    every = tuple(index.dataset.concepts.values())
    current = tuple(concept for concept in every if is_current_concept(concept))
    counted = every if include_history else current
    by_scheme = Counter(concept.scheme for concept in counted)
    by_kind = Counter(concept.kind for concept in counted)
    return DatasetInfoResponse(
        dataset=dataset,
        server_version=__version__,
        concepts_current=len(current),
        concepts_total=len(every),
        schemes=tuple(
            SchemeEntry.model_validate({**dict(scheme), "concepts": by_scheme[scheme.id]})
            for scheme in index.dataset.schemes
        ),
        kinds={kind: by_kind[kind] for kind in get_args(ConceptKind)},
        predicates=_catalog(index, include_history),
        last_release_changes=_last_release_changes(index),
    )


def _last_release_changes(index: ConceptIndex) -> LastReleaseChanges | None:
    current = index.dataset.meta.data_version
    for change in index.dataset.changes:
        if change.kind == "release" and change.data_version == current:
            counts = change.counts or {}
            return LastReleaseChanges(
                data_version=current,
                previous_version=change.previous_version,
                total=sum(amount for kind, amount in counts.items() if kind != "release"),
                counts=counts,
            )
    return None


def _catalog(index: ConceptIndex, include_history: bool) -> tuple[PredicateEntry, ...]:
    counts = Counter(
        relation.predicate
        for relation in index.dataset.relations
        if include_history or _is_current(index, relation)
    )
    return tuple(
        PredicateEntry.model_validate(
            {
                **dict(predicate),
                "hierarchical": predicate.name in HIERARCHICAL_PREDICATES,
                "relations": counts[predicate.name],
            }
        )
        for predicate in index.dataset.predicates.values()
    )


def _is_current(index: ConceptIndex, relation: Relation) -> bool:
    concepts = index.dataset.concepts
    return is_current_concept(concepts[relation.subject]) and is_current_relation(
        relation, concepts[relation.object]
    )
