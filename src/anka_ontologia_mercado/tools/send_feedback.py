from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from anka_ontologia_mercado import __version__, usage
from anka_ontologia_mercado.feedback_log import (
    MAX_CONTENT_CHARS,
    FeedbackRecord,
    Source,
    emit,
    emit_miss,
    utc_now,
)
from anka_ontologia_mercado.index import ConceptIndex
from anka_ontologia_mercado.update_check import LatestVersion

NAME = "send_feedback"
TITLE = "Send feedback"
DESCRIPTION = (
    "Records one piece of feedback about the answers or the coverage of this server as a line in the "
    "server log, for later review by its maintainers. It changes nothing in the knowledge base and "
    "returns only a confirmation."
)


class SendFeedbackResponse(BaseModel):
    recorded: Literal[True] = True


def register(server: MCPServer, index: ConceptIndex, latest_version: LatestVersion | None) -> None:
    data_version = index.dataset.meta.data_version

    def send_feedback(
        content: Annotated[
            str,
            Field(
                min_length=1,
                max_length=MAX_CONTENT_CHARS,
                description="Feedback text. Contract: this field does not accept personal data.",
            ),
        ],
        source: Annotated[Source, Field(description="Whether the feedback comes from the user or from the model.")],
        tool: Annotated[str | None, Field(description="Name of the tool the feedback is about.")] = None,
        query: Annotated[str | None, Field(description="Query that led to the feedback.")] = None,
    ) -> SendFeedbackResponse:
        emit(
            FeedbackRecord(
                ts=utc_now(),
                type="feedback",
                tool=tool,
                content=content,
                source=source,
                query=query,
                server_version=__version__,
                data_version=data_version,
            )
        )
        return SendFeedbackResponse()

    server.add_tool(
        usage.measured(NAME, send_feedback),
        name=NAME,
        title=TITLE,
        description=DESCRIPTION,
        annotations=ToolAnnotations(
            title=TITLE,
            read_only_hint=False,
            destructive_hint=False,
            idempotent_hint=False,
            open_world_hint=False,
        ),
    )
    usage.set_sink(lambda event: emit_miss(event, data_version))
