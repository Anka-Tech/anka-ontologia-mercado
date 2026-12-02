import functools
import time
from collections.abc import Callable
from contextvars import ContextVar
from dataclasses import dataclass
from enum import Enum

from mcp.server.context import CallNext, HandlerResult, ServerRequestContext
from pydantic import BaseModel


@dataclass(frozen=True)
class MissEvent:
    tool: str
    query: str


@dataclass(frozen=True)
class UseEvent:
    tool: str
    status: str
    seconds: float
    # Não grave este nome: é texto do cliente. Só a categoria de usage_log sai do processo.
    client_name: str | None


MissSink = Callable[[MissEvent], None]
UseSink = Callable[[UseEvent], None]

_sink: MissSink | None = None
_use_sink: UseSink | None = None


def set_sink(sink: MissSink | None) -> None:
    global _sink
    _sink = sink


def record_miss(tool: str, query: str) -> None:
    if _sink is not None:
        _sink(MissEvent(tool=tool, query=query))


def set_use_sink(sink: UseSink | None) -> None:
    global _use_sink
    _use_sink = sink


def record_use(event: UseEvent) -> None:
    if _use_sink is not None:
        _use_sink(event)


OK_STATUS = "ok"
ERROR_STATUS = "error"

_client_name: ContextVar[str | None] = ContextVar("client_name", default=None)


async def track_client(ctx: ServerRequestContext[object, object], call_next: CallNext) -> HandlerResult:
    if ctx.method != "tools/call":
        return await call_next(ctx)
    params = ctx.session.client_params
    token = _client_name.set(None if params is None else params.client_info.name)
    try:
        return await call_next(ctx)
    finally:
        _client_name.reset(token)


def measured[**P, R: BaseModel](tool: str, function: Callable[P, R]) -> Callable[P, R]:
    # Preserve a assinatura: o SDK monta o esquema da ferramenta a partir dela (functools.wraps a repassa).
    @functools.wraps(function)
    def run(*args: P.args, **kwargs: P.kwargs) -> R:
        started = time.perf_counter()
        status = ERROR_STATUS
        try:
            response = function(*args, **kwargs)
            status = _status_of(response)
            return response
        finally:
            record_use(
                UseEvent(
                    tool=tool,
                    status=status,
                    seconds=time.perf_counter() - started,
                    client_name=_client_name.get(),
                )
            )

    return run


def _status_of(response: BaseModel) -> str:
    status = getattr(response, "status", OK_STATUS)
    return status.value if isinstance(status, Enum) else str(status)
