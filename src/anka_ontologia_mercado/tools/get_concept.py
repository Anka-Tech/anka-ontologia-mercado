from typing import Annotated

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import usage
from anka_ontologia_mercado.index import Ambiguous, ConceptIndex, NotFound
from anka_ontologia_mercado.models import Concept, Mapping
from anka_ontologia_mercado.responses import ConceptRef, Coverage, RelationView, ResolutionStatus
from anka_ontologia_mercado.update_check import LatestVersion

NAME = "get_concept"
TITLE = "Get a concept"
DESCRIPTION = (
    "Full record of one concept, looked up by id or by exact label or synonym: definition, sources, "
    "mappings to other vocabularies, every outgoing relation, up to 20 incoming relations with their "
    "total, relations inherited from parent concepts, and how many non-current items were left out. "
    "A label shared by several concepts returns an `ambiguous` status with the candidates; an unknown "
    "term returns a `not_found` status with what the base covers."
)

INCOMING_SHOWN = 20


class ConceptRecord(Concept):
    mappings: tuple[Mapping, ...]


class IncomingRelations(BaseModel):
    total: int
    shown: int
    items: tuple[RelationView, ...]


class GetConceptResponse(BaseModel):
    status: ResolutionStatus
    omitted_non_current: int
    concept: ConceptRecord | None = None
    relations_out: tuple[RelationView, ...] | None = None
    relations_in: IncomingRelations | None = None
    inherited: tuple[RelationView, ...] | None = None
    candidates: tuple[ConceptRef, ...] | None = None
    query: str | None = None
    coverage: Coverage | None = None


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    def get_concept(
        concept: Annotated[str, Field(description="Concept id, or its exact preferred label or synonym.")],
        include_history: Annotated[
            bool,
            Field(description="Whether retired concepts, revoked norms and historical relations are included."),
        ] = False,
    ) -> GetConceptResponse:
        resolution = index.resolve(concept, include_history)
        if isinstance(resolution, NotFound):
            usage.record_miss(NAME, concept)
            return GetConceptResponse(
                status=ResolutionStatus.NOT_FOUND,
                omitted_non_current=resolution.omitted,
                query=concept,
                coverage=index.coverage(),
            )
        if isinstance(resolution, Ambiguous):
            return GetConceptResponse(
                status=ResolutionStatus.AMBIGUOUS,
                omitted_non_current=resolution.omitted,
                candidates=tuple(ConceptRef.from_concept(candidate) for candidate in resolution.candidates),
            )
        return _found(index, resolution.concept, include_history)

    server.add_tool(
        usage.measured(NAME, get_concept),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(title=TITLE, read_only_hint=True, open_world_hint=False),
    )


def _found(index: ConceptIndex, concept: Concept, include_history: bool) -> GetConceptResponse:
    outgoing = index.outgoing(concept.id, include_history)
    incoming = index.incoming(concept.id, include_history)
    inherited = index.inherited(concept.id, include_history)
    shown = incoming.items[:INCOMING_SHOWN]
    return GetConceptResponse(
        status=ResolutionStatus.FOUND,
        omitted_non_current=outgoing.omitted + incoming.omitted + inherited.omitted,
        concept=ConceptRecord.model_validate({**dict(concept), "mappings": index.mappings(concept.id)}),
        relations_out=outgoing.items,
        relations_in=IncomingRelations(total=len(incoming.items), shown=len(shown), items=shown),
        inherited=inherited.items,
    )
