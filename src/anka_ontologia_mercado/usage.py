from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class MissEvent:
    tool: str
    query: str


MissSink = Callable[[MissEvent], None]

_sink: MissSink | None = None


def set_sink(sink: MissSink | None) -> None:
    global _sink
    _sink = sink


def record_miss(tool: str, query: str) -> None:
    if _sink is not None:
        _sink(MissEvent(tool=tool, query=query))
