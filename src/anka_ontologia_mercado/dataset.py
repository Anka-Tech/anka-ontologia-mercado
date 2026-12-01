import os
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar, get_args

from pydantic import BaseModel, TypeAdapter, ValidationError

from anka_ontologia_mercado.models import (
    Change,
    ChangeKind,
    Concept,
    Mapping,
    Meta,
    Predicate,
    Relation,
    Scheme,
)

SUPPORTED_MAJOR = 1
DATA_DIR_VARIABLE = "ANKA_ONTOLOGIA_DATA"

_SEMVER = re.compile(r"(\d+)\.\d+\.\d+(?:[-+].*)?")

_Row = TypeVar("_Row", bound=BaseModel)
_Document = TypeVar("_Document")


class DatasetError(Exception):
    pass


class UnsupportedSchemaVersion(DatasetError):
    def __init__(self, found: str) -> None:
        super().__init__(
            f"export has schema_version {found}, but this server supports only up to {SUPPORTED_MAJOR}.x"
        )


class _VersionProbe(BaseModel):
    schema_version: str


@dataclass(frozen=True)
class Dataset:
    meta: Meta
    concepts: dict[str, Concept]
    relations: tuple[Relation, ...]
    mappings: tuple[Mapping, ...]
    predicates: dict[str, Predicate]
    schemes: tuple[Scheme, ...]
    changes: tuple[Change, ...]


def default_data_dir() -> Path:
    configured = os.environ.get(DATA_DIR_VARIABLE)
    if configured:
        return Path(configured)
    package = Path(__file__).resolve().parent
    packaged = package / "data"
    if package.parent.name == "src":
        repository = package.parent.parent / "data"
        if repository.is_dir() or not packaged.is_dir():
            return repository
    return packaged


def load_dataset(directory: Path) -> Dataset:
    _check_version(directory / "meta.json")
    meta = _read_document(directory / "meta.json", TypeAdapter(Meta))
    concepts = _read_concepts(directory / "concepts.jsonl")
    predicates = _read_document(directory / "predicates.json", TypeAdapter(tuple[Predicate, ...]))
    return Dataset(
        meta=meta,
        concepts=concepts,
        relations=_read_relations(directory / "relations.jsonl", concepts),
        mappings=tuple(mapping for _, mapping in _read_rows(directory / "mappings.jsonl", Mapping)),
        predicates={predicate.name: predicate for predicate in predicates},
        schemes=_read_document(directory / "schemes.json", TypeAdapter(tuple[Scheme, ...])),
        changes=_read_changes(directory / "changes.jsonl"),
    )


# Precisa rodar antes de validar o resto: uma versão maior pode mudar o formato dos outros campos.
def _check_version(path: Path) -> None:
    version = _read_document(path, TypeAdapter(_VersionProbe)).schema_version
    parsed = _SEMVER.fullmatch(version)
    if parsed is None:
        raise DatasetError(f"{path.name}: schema_version is not a semantic version: {version!r}")
    if int(parsed.group(1)) > SUPPORTED_MAJOR:
        raise UnsupportedSchemaVersion(version)


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise DatasetError(f"cannot read {path}: {error}") from error


def _read_document(path: Path, adapter: TypeAdapter[_Document]) -> _Document:
    try:
        return adapter.validate_json(_read_text(path))
    except ValidationError as error:
        raise DatasetError(f"{path.name}: {error}") from error


def _read_rows(path: Path, model: type[_Row]) -> Iterator[tuple[int, _Row]]:
    # Não troque por splitlines(): ele quebra em U+2028, que o JSON aceita cru dentro de texto.
    for number, line in enumerate(_read_text(path).split("\n"), start=1):
        if not line.strip():
            continue
        try:
            row = model.model_validate_json(line)
        except ValidationError as error:
            raise DatasetError(f"{path.name}, line {number}: {error}") from error
        yield number, row


def _read_concepts(path: Path) -> dict[str, Concept]:
    concepts: dict[str, Concept] = {}
    for number, concept in _read_rows(path, Concept):
        if concept.id in concepts:
            raise DatasetError(f"{path.name}, line {number}: repeated concept id {concept.id!r}")
        concepts[concept.id] = concept
    return concepts


def _read_changes(path: Path) -> tuple[Change, ...]:
    if not path.is_file():
        return ()
    known = frozenset(get_args(ChangeKind))
    return tuple(change for _, change in _read_rows(path, Change) if change.kind in known)


def _read_relations(path: Path, concepts: dict[str, Concept]) -> tuple[Relation, ...]:
    relations: list[Relation] = []
    for number, relation in _read_rows(path, Relation):
        for end in (relation.subject, relation.object):
            if end not in concepts:
                raise DatasetError(f"{path.name}, line {number}: concept {end!r} is not in the export")
        relations.append(relation)
    return tuple(relations)
