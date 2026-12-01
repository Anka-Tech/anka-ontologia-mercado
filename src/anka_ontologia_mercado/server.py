import importlib
import pkgutil
from typing import Protocol, runtime_checkable

from mcp.server import MCPServer
from starlette.applications import Starlette

from anka_ontologia_mercado import __version__, tools, usage
from anka_ontologia_mercado.dataset import Dataset
from anka_ontologia_mercado.index import ConceptIndex
from anka_ontologia_mercado.update_check import LatestVersion

SERVER_NAME = "Anka Ontologia de Mercado"


@runtime_checkable
class ToolModule(Protocol):
    def register(self, server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None: ...


def register_tools(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    for found in pkgutil.iter_modules(tools.__path__, f"{tools.__name__}."):
        module = importlib.import_module(found.name)
        if isinstance(module, ToolModule):
            module.register(server, index, latest_version)


def build_instructions(index: ConceptIndex) -> str:
    labels = {scheme.id: scheme.label for scheme in index.dataset.schemes}
    schemes = "\n".join(
        f"- {labels[scheme.id]} ({scheme.id}): {scheme.count}" for scheme in index.coverage().schemes
    )
    return (
        f"{SERVER_NAME} is a read-only knowledge base about the Brazilian financial market: "
        "its concepts, segments, systems and documents, and the relations between them. "
        "The content is written in Brazilian Portuguese.\n\n"
        f"Concept schemes, with the number of current concepts in each:\n{schemes}\n\n"
        "A default query brings only what is current. With include_history=true, answers also include "
        "retired concepts, revoked norms and historical relations. Each answer reports in "
        "omitted_non_current how many items were left out. A not_found status is a fact about the "
        "result: the base returned nothing for that term, and the answer says what the base covers.\n\n"
        "Answers saved from an earlier version of the data can go stale. Save the data_version together "
        "with each answer you keep (only get_dataset_info and list_changes return it), and before "
        "reusing a saved answer call list_changes with since=<that data_version> to see what changed "
        "after it (at most 100 changes per page, with limit and offset). Without since, list_changes "
        "returns the whole registry of changes, and a null registry_from means no changes were "
        "recorded yet."
    )


def build_server(dataset: Dataset, latest_version: LatestVersion | None = None) -> MCPServer:
    index = ConceptIndex(dataset)
    server = MCPServer(
        name=SERVER_NAME,
        title=SERVER_NAME,
        instructions=build_instructions(index),
        version=__version__,
        subscriptions=False,
        log_level="WARNING",
        middleware=[usage.track_client],
    )
    register_tools(server, index, latest_version)
    return server


def build_http_app(server: MCPServer, host: str) -> Starlette:
    return server.streamable_http_app(json_response=True, stateless_http=True, host=host)
