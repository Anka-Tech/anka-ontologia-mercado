from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import usage
from anka_ontologia_mercado.index import Ambiguous, ConceptIndex, NotFound
from anka_ontologia_mercado.models import Concept
from anka_ontologia_mercado.relations_query import QueryDirection, query_relations
from anka_ontologia_mercado.responses import ConceptRef, Coverage, RelationView, ResolutionStatus
from anka_ontologia_mercado.update_check import LatestVersion

NAME = "list_relations"
TITLE = "List relations of a concept"
DESCRIPTION = (
    "Relations of one concept of the Brazilian financial market, looked up by id or by exact label or "
    "synonym: outgoing, incoming or both, optionally of a single relation type, one page at a time, with "
    "the total and how many non-current relations were left out. A label shared by several concepts "
    "returns an `ambiguous` status with the candidates, an unknown term a `not_found` status with what "
    "the base covers, and a relation type outside the catalog an `unknown_predicate` status with the "
    "valid names. The content is written in Brazilian Portuguese."
)

DEFAULT_LIMIT = 50
MAX_LIMIT = 200


class ListRelationsResponse(BaseModel):
    status: ResolutionStatus | Literal["unknown_predicate"]
    omitted_non_current: int
    concept: ConceptRef | None = None
    direction: QueryDirection | None = None
    predicate: str | None = None
    total: int | None = None
    offset: int | None = None
    limit: int | None = None
    next_offset: int | None = None
    relations: tuple[RelationView, ...] | None = None
    candidates: tuple[ConceptRef, ...] | None = None
    query: str | None = None
    coverage: Coverage | None = None
    valid_predicates: tuple[str, ...] | None = None


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    def list_relations(
        concept: Annotated[str, Field(description="Concept id, or its exact preferred label or synonym.")],
        direction: Annotated[
            QueryDirection,
            Field(description="`out`: the concept is the subject; `in`: it is the object; `both`: either."),
        ] = "both",
        predicate: Annotated[str | None, Field(description="Relation type name, as in the catalog.")] = None,
        limit: Annotated[
            int, Field(ge=1, le=MAX_LIMIT, description="Maximum number of relations.")
        ] = DEFAULT_LIMIT,
        offset: Annotated[int, Field(ge=0, description="Number of relations skipped before the page.")] = 0,
        include_history: Annotated[
            bool,
            Field(description="Whether retired concepts, revoked norms and historical relations are included."),
        ] = False,
    ) -> ListRelationsResponse:
        resolution = index.resolve(concept, include_history)
        if isinstance(resolution, NotFound):
            usage.record_miss(NAME, concept)
            return ListRelationsResponse(
                status=ResolutionStatus.NOT_FOUND,
                omitted_non_current=resolution.omitted,
                query=concept,
                coverage=index.coverage(),
            )
        if isinstance(resolution, Ambiguous):
            return ListRelationsResponse(
                status=ResolutionStatus.AMBIGUOUS,
                omitted_non_current=resolution.omitted,
                candidates=tuple(ConceptRef.from_concept(candidate) for candidate in resolution.candidates),
            )
        if predicate is not None and predicate not in index.dataset.predicates:
            return ListRelationsResponse(
                status="unknown_predicate",
                omitted_non_current=0,
                predicate=predicate,
                valid_predicates=tuple(sorted(index.dataset.predicates)),
            )
        return _found(index, resolution.concept, direction, predicate, limit, offset, include_history)

    server.add_tool(
        usage.measured(NAME, list_relations),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(title=TITLE, read_only_hint=True, open_world_hint=False),
    )


def _found(
    index: ConceptIndex,
    concept: Concept,
    direction: QueryDirection,
    predicate: str | None,
    limit: int,
    offset: int,
    include_history: bool,
) -> ListRelationsResponse:
    page = query_relations(index, concept.id, direction, predicate, limit, offset, include_history)
    return ListRelationsResponse(
        status=ResolutionStatus.FOUND,
        omitted_non_current=page.omitted,
        concept=ConceptRef.from_concept(concept),
        direction=direction,
        predicate=predicate,
        total=page.total,
        offset=offset,
        limit=limit,
        next_offset=page.next_offset,
        relations=page.items,
    )
