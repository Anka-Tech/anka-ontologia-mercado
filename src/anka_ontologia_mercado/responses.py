from enum import Enum
from typing import Literal

from pydantic import BaseModel

from anka_ontologia_mercado.models import (
    Concept,
    ConceptKind,
    ConceptStatus,
    RelationConfidence,
    Source,
)


class ResolutionStatus(str, Enum):
    FOUND = "found"
    AMBIGUOUS = "ambiguous"
    NOT_FOUND = "not_found"


class ConceptRef(BaseModel):
    id: str
    prefLabel: str
    scheme: str | None
    kind: ConceptKind
    status: ConceptStatus

    @classmethod
    def from_concept(cls, concept: Concept) -> "ConceptRef":
        return cls(
            id=concept.id,
            prefLabel=concept.prefLabel,
            scheme=concept.scheme,
            kind=concept.kind,
            status=concept.status,
        )


class RelationView(BaseModel):
    direction: Literal["out", "in"]
    predicate: str
    inverse_predicate: str | None
    other: ConceptRef
    confidence: RelationConfidence
    sources: tuple[Source, ...]
    historical: bool
    valid_from: str | None
    valid_until: str | None
    inherited_from: str | None = None


class SchemeCoverage(BaseModel):
    id: str
    count: int


class Coverage(BaseModel):
    domain: str
    language: str
    schemes: tuple[SchemeCoverage, ...]
