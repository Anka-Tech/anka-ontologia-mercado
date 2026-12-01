import argparse
import sys
from pathlib import Path
from typing import Literal

import uvicorn
from pydantic import BaseModel

from anka_ontologia_mercado.dataset import DatasetError, default_data_dir, load_dataset
from anka_ontologia_mercado.server import build_http_app, build_server
from anka_ontologia_mercado.update_check import fetch_latest_version


class Options(BaseModel):
    transport: Literal["stdio", "http"]
    host: str
    port: int
    data_dir: Path | None


def main(argv: list[str] | None = None) -> int:
    options = _parse(argv)
    try:
        dataset = load_dataset(options.data_dir or default_data_dir())
    except DatasetError as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 1
    if options.transport == "stdio":
        build_server(dataset, latest_version=fetch_latest_version).run("stdio")
    else:
        app = build_http_app(build_server(dataset), options.host)
        # Mantenha o access log desligado: ele grava o IP do cliente.
        uvicorn.run(app, host=options.host, port=options.port, access_log=False)
    return 0


def _parse(argv: list[str] | None) -> Options:
    parser = argparse.ArgumentParser(prog="anka-ontologia-mercado")
    parser.add_argument("--transport", choices=("stdio", "http"), default="stdio")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--data-dir", type=Path)
    return Options.model_validate(vars(parser.parse_args(argv)))


if __name__ == "__main__":
    sys.exit(main())
