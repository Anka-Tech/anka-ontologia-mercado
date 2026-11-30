import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from pydantic import BaseModel, ValidationError

from anka_ontologia_mercado.feedback_log import EVENT, FeedbackRecord

FILTER_PATTERN = '{ $.event = "' + EVENT + '" }'
DEFAULT_SINCE = "30d"

_SINCE = re.compile(r"([0-9]+)([mhd])")
_UNIT_MS = {"m": 60_000, "h": 3_600_000, "d": 86_400_000}


class ExportError(Exception):
    pass


class LogEvent(BaseModel):
    message: str


class LogEvents(BaseModel):
    events: tuple[LogEvent, ...]


class Options(BaseModel):
    log_group: str | None
    from_file: Path | None
    since: str
    profile: str | None
    region: str | None
    out: Path


def main(argv: list[str] | None = None) -> int:
    options = _parse(argv)
    try:
        records, invalid = _read_records(_load(options))
        lines = [json.dumps(record.model_dump(mode="json")) + "\n" for record in records]
        options.out.write_text("".join(lines), encoding="utf-8")
    except (ExportError, OSError, UnicodeDecodeError) as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 1
    print(f"{len(records)} records written to {options.out}, {invalid} invalid lines skipped", file=sys.stderr)
    return 0


def parse_events(payload: LogEvents) -> list[FeedbackRecord]:
    records, _ = _read_records(payload)
    return records


def fetch_events(log_group: str, since: str, profile: str | None, region: str | None) -> LogEvents:
    command = [
        "aws",
        "logs",
        "filter-log-events",
        "--log-group-name",
        log_group,
        "--filter-pattern",
        FILTER_PATTERN,
        "--start-time",
        str(_start_time_ms(since)),
        "--output",
        "json",
        "--no-cli-pager",
    ]
    if profile is not None:
        command += ["--profile", profile]
    if region is not None:
        command += ["--region", region]
    try:
        completed = subprocess.run(
            command, capture_output=True, encoding="utf-8", errors="replace", check=False
        )
    except FileNotFoundError:
        raise ExportError("the `aws` CLI was not found in PATH") from None
    if completed.returncode != 0:
        raise ExportError(f"`aws` exited with {completed.returncode}: {completed.stderr.strip()}")
    return _read_payload(completed.stdout)


def _load(options: Options) -> LogEvents:
    if options.from_file is not None:
        return _read_payload(options.from_file.read_text(encoding="utf-8"))
    if options.log_group is None:
        raise ExportError("give --log-group or --from-file")
    return fetch_events(options.log_group, options.since, options.profile, options.region)


def _start_time_ms(since: str) -> int:
    window = _SINCE.fullmatch(since)
    if window is None:
        raise ExportError("--since takes a number followed by m, h or d, such as 30d")
    amount, unit = window.groups()
    return max(0, int(time.time() * 1000) - int(amount) * _UNIT_MS[unit])


def _read_payload(text: str) -> LogEvents:
    # json.loads de propósito: o parser JSON do pydantic recusa surrogate solto, que o log pode trazer.
    try:
        return LogEvents.model_validate(json.loads(text))
    except (ValueError, RecursionError):
        # Não encadeie o erro: a mensagem dele cita o conteúdo do log.
        raise ExportError("the input is not the JSON that `aws logs filter-log-events` writes") from None


def _read_records(payload: LogEvents) -> tuple[list[FeedbackRecord], int]:
    records: list[FeedbackRecord] = []
    invalid = 0
    for event in payload.events:
        try:
            line: object = json.loads(event.message)
        except (ValueError, RecursionError):
            continue
        if not isinstance(line, dict) or line.get("event") != EVENT:
            continue
        try:
            records.append(FeedbackRecord.model_validate(line))
        except ValidationError:
            invalid += 1
    return sorted(records, key=lambda record: record.ts), invalid


def _parse(argv: list[str] | None) -> Options:
    parser = argparse.ArgumentParser(prog="python -m anka_ontologia_mercado.export_feedback")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--log-group", help="CloudWatch Logs group to read with the aws CLI")
    source.add_argument("--from-file", type=Path, help="saved output of aws logs filter-log-events")
    parser.add_argument("--since", default=DEFAULT_SINCE, help="window read from the log group: 45m, 12h, 30d")
    parser.add_argument("--profile", help="aws CLI profile")
    parser.add_argument("--region", help="aws region")
    parser.add_argument("--out", type=Path, required=True, help="JSONL file to write")
    return Options.model_validate(vars(parser.parse_args(argv)))


if __name__ == "__main__":
    sys.exit(main())
