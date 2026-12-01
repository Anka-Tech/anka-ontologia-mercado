import base64
import hmac
import json
import logging
import os

import anyio
import httpx2
from pydantic import BaseModel, Field, ValidationError

from anka_ontologia_mercado import usage
from anka_ontologia_mercado.dataset import default_data_dir, load_dataset
from anka_ontologia_mercado.server import build_http_app, build_server
from anka_ontologia_mercado.usage_log import emit_use

MCP_PATH = "/mcp"
MAX_BODY_BYTES = 65536
ORIGIN_SECRET_VARIABLE = "ANKA_ORIGIN_SECRET"
ORIGIN_SECRET_HEADER = "x-origin-secret"
FORWARDED_HEADERS = frozenset({"accept", "content-type"})
FORWARDED_HEADER_PREFIX = "mcp-"

# Não religue: o log do SDK repete trechos do corpo do pedido, e na Lambda ele vai para o CloudWatch.
logging.getLogger("mcp").setLevel(logging.CRITICAL + 1)
# Não volte a INFO: o httpx2 loga uma linha por pedido, e o endpoint público não tem login.
logging.getLogger("httpx2").setLevel(logging.WARNING)

_DATASET = load_dataset(default_data_dir())
_SERVER = build_server(_DATASET)
usage.set_use_sink(lambda event: emit_use(event, _DATASET.meta.data_version))


class _Http(BaseModel):
    method: str


class _RequestContext(BaseModel):
    http: _Http


class _Event(BaseModel):
    raw_path: str = Field(alias="rawPath")
    request_context: _RequestContext = Field(alias="requestContext")
    headers: dict[str, str] = Field(default_factory=dict)
    body: str | None = None
    is_base64_encoded: bool = Field(default=False, alias="isBase64Encoded")


class _Response(BaseModel):
    status_code: int = Field(serialization_alias="statusCode")
    headers: dict[str, str]
    body: str
    is_base64_encoded: bool = Field(default=False, serialization_alias="isBase64Encoded")


def handler(event: dict[str, object], context: object) -> dict[str, object]:
    try:
        response = _answer(event)
    except Exception:
        # Não registre nem relance: a mensagem da exceção pode trazer o corpo do pedido.
        response = _error(500, "internal error")
    return response.model_dump(by_alias=True)


def _answer(event: dict[str, object]) -> _Response:
    try:
        request = _Event.model_validate(event)
    except ValidationError:
        return _error(400, "invalid event")
    headers = {name.lower(): value for name, value in request.headers.items()}
    if not _has_origin_secret(headers):
        return _error(403, "forbidden")
    if request.raw_path != MCP_PATH:
        return _error(404, "not found")
    if request.request_context.http.method != "POST":
        return _error(405, "method not allowed", {"allow": "POST"})
    try:
        body = _decode(request)
    except ValueError:
        return _error(400, "invalid body")
    if len(body) > MAX_BODY_BYTES:
        return _error(413, "request body too large")
    return anyio.run(_forward, body, headers)


def _has_origin_secret(headers: dict[str, str]) -> bool:
    secret = os.environ.get(ORIGIN_SECRET_VARIABLE)
    if secret is None:
        return True
    received = headers.get(ORIGIN_SECRET_HEADER)
    # compare_digest recusa str fora de ASCII; surrogatepass cobre o que o JSON do evento deixa passar.
    return received is not None and hmac.compare_digest(
        received.encode(errors="surrogatepass"), secret.encode(errors="surrogatepass")
    )


def _error(status_code: int, message: str, headers: dict[str, str] | None = None) -> _Response:
    return _Response(
        status_code=status_code,
        headers={"content-type": "application/json", **(headers or {})},
        body=json.dumps({"error": message}),
    )


def _decode(request: _Event) -> bytes:
    body = request.body or ""
    if request.is_base64_encoded:
        return base64.b64decode(body, validate=True)
    return body.encode()


async def _forward(body: bytes, headers: dict[str, str]) -> _Response:
    # O host precisa ficar fora do loopback, senão o SDK responde 421 ao hostname da Function URL.
    app = build_http_app(_SERVER, host="0.0.0.0")
    transport = httpx2.ASGITransport(app=app, raise_app_exceptions=False)
    # Lista de permissão: os demais cabeçalhos levam o IP do cliente e o segredo de origem.
    forwarded = {
        name: value
        for name, value in headers.items()
        if name in FORWARDED_HEADERS or name.startswith(FORWARDED_HEADER_PREFIX)
    }
    # Um app por pedido: o session_manager.run() do SDK só pode ser chamado uma vez por instância.
    async with _SERVER.session_manager.run():
        async with httpx2.AsyncClient(transport=transport, base_url="https://lambda") as client:
            answer = await client.post(MCP_PATH, content=body, headers=forwarded)
    if answer.is_server_error:
        return _error(answer.status_code, "internal error")
    return _Response(status_code=answer.status_code, headers=dict(answer.headers), body=answer.text)
