import http.client
import json
import re
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeout

LatestVersion = Callable[[], str]

PYPI_URL = "https://pypi.org/pypi/anka-ontologia-mercado/json"
TOTAL_TIMEOUT_SECONDS = 2.0
_VERSION = re.compile(r"([0-9]{4})\.([0-9]{1,2})\.([0-9]{1,2})(?:\.post([0-9]+))?")
_Parsed = tuple[int, int, int, int]


def compare_versions(left: str, right: str) -> int:
    first, second = _parse(left), _parse(right)
    return (first > second) - (first < second)


def fetch_latest_version(url: str = PYPI_URL) -> str:
    pool = ThreadPoolExecutor(max_workers=1)
    try:
        # O teto de 2 s é do total da consulta, não de cada operação de rede.
        return pool.submit(_download, url).result(timeout=TOTAL_TIMEOUT_SECONDS)
    except FutureTimeout as error:
        raise TimeoutError("consulta ao PyPI passou do teto") from error
    finally:
        pool.shutdown(wait=False, cancel_futures=True)


def _download(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "anka-ontologia-mercado"})
    try:
        with urllib.request.urlopen(request, timeout=TOTAL_TIMEOUT_SECONDS) as response:
            document = json.load(response)
    except http.client.HTTPException as error:
        raise OSError(f"resposta HTTP truncada ou inválida: {error!r}") from error
    info = document.get("info") if isinstance(document, dict) else None
    version = info.get("version") if isinstance(info, dict) else None
    if not isinstance(version, str):
        raise ValueError("resposta do PyPI sem info.version")
    _parse(version)
    return version


def _parse(text: str) -> _Parsed:
    found = _VERSION.fullmatch(text)
    if found is None:
        raise ValueError(f"versão fora do formato AAAA.M.D[.postN]: {text!r}")
    year, month, day, post = found.groups()
    return int(year), int(month), int(day), int(post or 0)
