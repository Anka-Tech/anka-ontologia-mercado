import json
import sys
from datetime import datetime, timedelta, timezone
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ValidationError, field_validator

from anka_ontologia_mercado import __version__
from anka_ontologia_mercado.feedback_log import utc_now
from anka_ontologia_mercado.usage import UseEvent

EVENT = "anka_uso"

Tool = Literal[
    "search_concepts", "get_concept", "list_relations", "list_changes", "get_dataset_info", "send_feedback"
]
Status = Literal[
    "found", "ambiguous", "not_found", "unknown_predicate", "unknown_version", "unknown_kind", "ok", "erro"
]
Latency = Literal["lt_100ms", "100ms_1s", "1s_5s", "gte_5s"]
Client = Literal["claude_code", "codex", "cursor", "outro", "desconhecido"]

# Uma linha por categoria; só entra nome com fonte confirmada. Chave: prefixo do nome já normalizado.
CLIENT_CATEGORIES: dict[str, Client] = {
    "claude_code": "claude_code",
    "codex": "codex",
    "cursor": "cursor",
}

LATENCY_BANDS: tuple[tuple[float, Latency], ...] = ((0.1, "lt_100ms"), (1.0, "100ms_1s"), (5.0, "1s_5s"))


class UsageRecord(BaseModel):
    event: Literal["anka_uso"] = EVENT
    hour: AwareDatetime
    tool: Tool
    status: Status
    latency: Latency
    client: Client
    server_version: str
    data_version: str

    @field_validator("hour")
    @classmethod
    def _truncated_utc_hour(cls, hour: datetime) -> datetime:
        if hour.utcoffset() != timedelta(0) or (hour.minute, hour.second, hour.microsecond) != (0, 0, 0):
            raise ValueError("hour is the UTC hour, truncated")
        return hour


def client_category(name: str | None) -> Client:
    if name is None:
        return "desconhecido"
    normalized = name.lower().replace(" ", "_").replace("-", "_")
    for prefix, category in CLIENT_CATEGORIES.items():
        if normalized.startswith(prefix):
            return category
    return "outro"


def latency_band(seconds: float) -> Latency:
    for limit, band in LATENCY_BANDS:
        if seconds < limit:
            return band
    return "gte_5s"


def emit_use(event: UseEvent, data_version: str) -> None:
    hour = utc_now().astimezone(timezone.utc).replace(minute=0, second=0, microsecond=0)
    try:
        record = UsageRecord.model_validate(
            {
                "hour": hour,
                "tool": event.tool,
                "status": event.status,
                "latency": latency_band(event.seconds),
                "client": client_category(event.client_name),
                "server_version": __version__,
                "data_version": data_version,
            }
        )
    except ValidationError:
        # Descarte em silêncio: a mensagem do erro repetiria o valor recusado, e o log não derruba a ferramenta.
        return
    # Mantenha ascii e stderr: U+2028 cru quebra a linha e no stdio o stdout é do protocolo.
    sys.stderr.write(json.dumps(record.model_dump(mode="json")) + "\n")
    sys.stderr.flush()
