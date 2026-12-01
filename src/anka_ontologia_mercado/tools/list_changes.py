from typing import Annotated, Literal, get_args

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import usage
from anka_ontologia_mercado.changes_query import is_known_version, known_versions, query_changes, registry_from
from anka_ontologia_mercado.index import Ambiguous, ConceptIndex, NotFound
from anka_ontologia_mercado.models import Change, ChangeKind
from anka_ontologia_mercado.responses import ConceptRef, Coverage, ResolutionStatus
from anka_ontologia_mercado.update_check import LatestVersion

NAME = "list_changes"
TITLE = "List changes of the data"
DESCRIPTION = (
    "What changed in this knowledge base about the Brazilian financial market between releases: concepts "
    "added, changed or retired, relations and mappings added, changed or removed, and one `release` line "
    "per data version. Call it with `since=<the data_version you had when you saved an answer>` before "
    "reusing an answer saved from an earlier version of the data; without `since` it returns the whole "
    "registry. Save the `data_version` together with the answer: only `get_dataset_info` and this tool "
    "return it. `since` is exclusive and must be a data version of a `release` line or the current one, "
    "otherwise the status is `unknown_version` with the known versions. Optionally filter by `kind` and by "
    "`concept` (id, or exact label or synonym; it matches the concept lines, both ends of a relation and "
    "the subject of a mapping; retired concepts are accepted). Results come in ascending data version, "
    "one page at a time. `registry_from` is the first data version in the registry: changes before it "
    "were not recorded, and a null `registry_from` means there is no registry yet, not that nothing "
    "changed. Before/after values cover only short fields; read long ones with `get_concept`. A `kind` "
    "outside the valid ones returns `unknown_kind` with the valid values, a label shared by several "
    "concepts an `ambiguous` status with the candidates, and an unknown term a `not_found` status. The "
    "content is written in Brazilian Portuguese."
)

DEFAULT_LIMIT = 50
MAX_LIMIT = 100


class ListChangesResponse(BaseModel):
    status: ResolutionStatus | Literal["unknown_version", "unknown_kind"]
    data_version: str
    since: str | None = None
    kind: str | None = None
    concept: ConceptRef | None = None
    total: int | None = None
    offset: int | None = None
    limit: int | None = None
    next_offset: int | None = None
    registry_from: str | None = None
    changes: tuple[Change, ...] | None = None
    known_versions: tuple[str, ...] | None = None
    valid_kinds: tuple[str, ...] | None = None
    candidates: tuple[ConceptRef, ...] | None = None
    query: str | None = None
    coverage: Coverage | None = None
    omitted_non_current: int | None = None


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    dataset = index.dataset
    current = dataset.meta.data_version

    def list_changes(
        since: Annotated[
            str | None,
            Field(
                description=(
                    "The data_version you already know; only later lines are returned (exclusive). "
                    "Omit it to get the whole registry."
                )
            ),
        ] = None,
        kind: Annotated[
            str | None, Field(
                description=(
                    "Only lines of this kind: " + ", ".join(get_args(ChangeKind)) + "."
                )
            )
        ] = None,
        concept: Annotated[
            str | None,
            Field(description="Concept id, or its exact preferred label or synonym."),
        ] = None,
        limit: Annotated[
            int, Field(ge=1, le=MAX_LIMIT, description="Maximum number of lines.")
        ] = DEFAULT_LIMIT,
        offset: Annotated[int, Field(ge=0, description="Number of lines skipped before the page.")] = 0,
    ) -> ListChangesResponse:
        if since is not None and not is_known_version(dataset, since):
            return ListChangesResponse(
                status="unknown_version", data_version=current, since=since, known_versions=known_versions(dataset)
            )
        if kind is not None and kind not in get_args(ChangeKind):
            return ListChangesResponse(
                status="unknown_kind", data_version=current, kind=kind, valid_kinds=get_args(ChangeKind)
            )
        ref = None
        if concept is not None:
            resolution = index.resolve(concept, include_history=True)
            if isinstance(resolution, NotFound):
                usage.record_miss(NAME, concept)
                return ListChangesResponse(
                    status=ResolutionStatus.NOT_FOUND,
                    data_version=current,
                    omitted_non_current=resolution.omitted,
                    query=concept,
                    coverage=index.coverage(),
                )
            if isinstance(resolution, Ambiguous):
                return ListChangesResponse(
                    status=ResolutionStatus.AMBIGUOUS,
                    data_version=current,
                    omitted_non_current=resolution.omitted,
                    candidates=tuple(ConceptRef.from_concept(candidate) for candidate in resolution.candidates),
                )
            ref = ConceptRef.from_concept(resolution.concept)
        page = query_changes(dataset, since, kind, None if ref is None else ref.id, limit, offset)
        return ListChangesResponse(
            status=ResolutionStatus.FOUND,
            data_version=current,
            since=since,
            kind=kind,
            concept=ref,
            total=page.total,
            offset=offset,
            limit=limit,
            next_offset=page.next_offset,
            registry_from=registry_from(dataset),
            changes=page.items,
        )

    server.add_tool(
        usage.measured(NAME, list_changes),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(title=TITLE, read_only_hint=True, open_world_hint=False),
    )
