import json
import re
import sys
import threading
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Annotated, Literal

from pydantic import AfterValidator, AwareDatetime, BaseModel, model_validator

from anka_ontologia_mercado import __version__
from anka_ontologia_mercado.usage import MissEvent

EVENT = "anka_feedback"
# Não iguale a EVENT: o export contaria a linha de resumo como registro inválido.
DROPPED_EVENT = "anka_feedback_dropped"
MAX_CONTENT_CHARS = 2000
MAX_QUERY_CHARS = 200
MAX_TOOL_CHARS = 100
LIMIT_WINDOW = timedelta(seconds=60)

RecordType = Literal["feedback", "miss"]
MAX_LINES_PER_WINDOW: dict[RecordType, int] = {"feedback": 5, "miss": 20}

EMAIL = re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CNPJ_OR_CPF = re.compile(r"(?P<cnpj>\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})|(?<!\d)\d{3}\.?\d{3}\.?\d{3}-?\d{2}(?!\d)")
PHONE = re.compile(r"(?<!\d)(?:\+55\s?)?(?:\(\d{2}\)\s?|\d{2}\s?)?9?\d{4}-?\d{4}(?!\d)")


def _mask_cpf(match: re.Match[str]) -> str:
    return match.group() if match.group("cnpj") else "[cpf]"


# Não reordene: o CPF sai antes do telefone, senão 11 dígitos viram telefone.
def mask_personal_data(text: str) -> str:
    text = EMAIL.sub("[email]", text)
    text = CNPJ_OR_CPF.sub(_mask_cpf, text)
    return PHONE.sub("[telefone]", text)


Source = Literal["user", "model"]
ToolName = Annotated[str, AfterValidator(mask_personal_data), AfterValidator(lambda name: name[:MAX_TOOL_CHARS])]
Query = Annotated[str, AfterValidator(mask_personal_data), AfterValidator(lambda query: query[:MAX_QUERY_CHARS])]
Content = Annotated[
    str, AfterValidator(mask_personal_data), AfterValidator(lambda content: content[:MAX_CONTENT_CHARS])
]


class FeedbackRecord(BaseModel):
    ts: AwareDatetime
    type: RecordType
    tool: ToolName | None
    content: Content | None
    source: Source
    query: Query | None
    server_version: str
    data_version: str

    @model_validator(mode="after")
    def _text_matches_type(self) -> "FeedbackRecord":
        if self.type == "feedback" and self.content is None:
            raise ValueError("a feedback record needs content")
        if self.type == "miss" and (self.content is not None or self.query is None):
            raise ValueError("a miss record has a query and no content")
        return self


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class DroppedSummary(BaseModel):
    event: str = DROPPED_EVENT
    window_start: AwareDatetime
    feedback: int
    miss: int


@dataclass
class _Window:
    started_at: datetime
    written: Counter[RecordType] = field(default_factory=Counter)
    dropped: Counter[RecordType] = field(default_factory=Counter)


class LineLimit:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._window: _Window | None = None

    def admits(self, record_type: RecordType) -> bool:
        with self._lock:
            # Não troque por time.monotonic: ele pode não avançar com a instância da Lambda congelada.
            window = self._current_window(utc_now())
            if window.written[record_type] >= MAX_LINES_PER_WINDOW[record_type]:
                window.dropped[record_type] += 1
                return False
            window.written[record_type] += 1
            return True

    def _current_window(self, now: datetime) -> _Window:
        if self._window is not None:
            if timedelta(0) <= now - self._window.started_at < LIMIT_WINDOW:
                return self._window
            if self._window.dropped:
                _write_summary(self._window)
        self._window = _Window(started_at=now)
        return self._window


line_limit = LineLimit()


def emit(record: FeedbackRecord) -> None:
    if line_limit.admits(record.type):
        _write_line({"event": EVENT, **record.model_dump(mode="json")})


def _write_summary(window: _Window) -> None:
    summary = DroppedSummary(
        window_start=window.started_at,
        feedback=window.dropped["feedback"],
        miss=window.dropped["miss"],
    )
    _write_line(summary.model_dump(mode="json"))


def _write_line(line: dict[str, object]) -> None:
    # Mantenha ascii e stderr: U+2028 cru quebra a linha e no stdio o stdout é do protocolo.
    sys.stderr.write(json.dumps(line) + "\n")
    sys.stderr.flush()


def emit_miss(event: MissEvent, data_version: str) -> None:
    emit(
        FeedbackRecord(
            ts=utc_now(),
            type="miss",
            tool=event.tool,
            content=None,
            source="model",
            query=event.query,
            server_version=__version__,
            data_version=data_version,
        )
    )
