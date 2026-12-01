import re
from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import usage
from anka_ontologia_mercado.index import ConceptIndex
from anka_ontologia_mercado.models import Concept, ConceptConfidence, ConceptKind, ConceptStatus
from anka_ontologia_mercado.responses import Coverage, ResolutionStatus
from anka_ontologia_mercado.update_check import LatestVersion

NAME = "search_concepts"
TITLE = "Search concepts"
DESCRIPTION = (
    "Concepts of the Brazilian financial market whose preferred label or synonym matches the query, "
    "ignoring case and accents: exact matches first, then prefix matches, then partial matches. "
    "Returns the total number of matches, up to `limit` results with a short definition snippet, and "
    "how many non-current matches were left out. A `not_found` status also carries what the base covers."
)

DEFAULT_LIMIT = 10
MAX_LIMIT = 25
SNIPPET_LENGTH = 200

_SENTENCE_END = re.compile(r"[.!?](?=\s+[A-ZÀ-Þ])")
_ABBREVIATION = re.compile(
    r"\b(?:arts?|circ|cf|dec|dra?|inc|instr|prof|resol|res|sra?|[a-z])$", re.IGNORECASE
)


class SearchResult(BaseModel):
    id: str
    prefLabel: str
    scheme: str | None
    kind: ConceptKind
    snippet: str
    confidence: ConceptConfidence
    status: ConceptStatus


class SearchConceptsResponse(BaseModel):
    status: Literal[ResolutionStatus.FOUND, ResolutionStatus.NOT_FOUND]
    query: str
    total: int
    results: list[SearchResult]
    omitted_non_current: int
    coverage: Coverage | None = None


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    def search_concepts(
        query: Annotated[str, Field(description="Term looked up in concept labels and synonyms.")],
        limit: Annotated[int, Field(ge=1, le=MAX_LIMIT, description="Maximum number of results.")] = DEFAULT_LIMIT,
        include_history: Annotated[
            bool, Field(description="Whether retired concepts and revoked norms are matched too.")
        ] = False,
    ) -> SearchConceptsResponse:
        found = index.search(query, include_history)
        if not found.matches:
            usage.record_miss(NAME, query)
        return SearchConceptsResponse(
            status=ResolutionStatus.FOUND if found.matches else ResolutionStatus.NOT_FOUND,
            query=query,
            total=len(found.matches),
            results=[_result(concept) for concept in found.matches[:limit]],
            omitted_non_current=found.omitted,
            coverage=None if found.matches else index.coverage(),
        )

    server.add_tool(
        usage.measured(NAME, search_concepts),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(title=TITLE, read_only_hint=True, open_world_hint=False),
    )


def _result(concept: Concept) -> SearchResult:
    return SearchResult(
        id=concept.id,
        prefLabel=concept.prefLabel,
        scheme=concept.scheme,
        kind=concept.kind,
        snippet=_snippet(concept.definition),
        confidence=concept.confidence,
        status=concept.status,
    )


def _snippet(definition: str) -> str:
    return _first_sentence(definition.strip())[:SNIPPET_LENGTH].rstrip()


def _first_sentence(text: str) -> str:
    for end in _SENTENCE_END.finditer(text):
        if end.group() == "." and _ABBREVIATION.search(text, 0, end.start()):
            continue
        return text[: end.end()]
    return text
