from typing import Literal

from pydantic import BaseModel, ConfigDict

ConceptKind = Literal["concept", "segment", "system", "document"]
ConceptConfidence = Literal["verified", "unverified"]
ConceptStatus = Literal["current", "retired"]
LegalStatus = Literal["in_force", "amended", "revoked", "in_consultation", "unknown"]
RelationConfidence = Literal["sourced", "unsourced"]
MappingPredicate = Literal["exactMatch", "closeMatch", "broadMatch", "relatedMatch"]
ChangeKind = Literal[
    "release",
    "concept_added",
    "concept_changed",
    "concept_retired",
    "relation_added",
    "relation_changed",
    "relation_removed",
    "mapping_added",
    "mapping_changed",
    "mapping_removed",
]


class ExportModel(BaseModel):
    # Campo desconhecido precisa ser ignorado: um export de versão menor mais nova tem de carregar.
    model_config = ConfigDict(frozen=True, extra="ignore")


class Source(ExportModel):
    url: str
    checked_at: str


class Meta(ExportModel):
    schema_version: str
    data_version: str
    rules_version: str
    license: str


class Concept(ExportModel):
    id: str
    kind: ConceptKind
    scheme: str | None = None
    prefLabel: str
    altLabels: tuple[str, ...]
    definition: str
    confidence: ConceptConfidence
    status: ConceptStatus
    retired_at: str | None = None
    replaced_by: str | None = None
    verified_at: str | None = None
    sources: tuple[Source, ...]
    legal_status: LegalStatus | None = None
    valid_from: str | None = None
    valid_until: str | None = None
    successor: str | None = None
    official_text_url: str | None = None


class Relation(ExportModel):
    subject: str
    predicate: str
    object: str
    confidence: RelationConfidence
    sources: tuple[Source, ...]
    historical: bool
    valid_from: str | None = None
    valid_until: str | None = None


class Mapping(ExportModel):
    subject: str
    predicate: MappingPredicate
    uri: str
    vocabulary: str
    term: str
    sources: tuple[Source, ...]


class ChangeRelation(ExportModel):
    subject: str
    predicate: str
    object: str


class ChangeMapping(ExportModel):
    subject: str
    uri: str


class Change(ExportModel):
    data_version: str
    # Não troque por `ChangeKind`: kind novo de versão menor tem de carregar.
    kind: str
    concept: str | None = None
    relation: ChangeRelation | None = None
    mapping: ChangeMapping | None = None
    fields: tuple[str, ...] = ()
    before: dict[str, str | bool | None] | None = None
    after: dict[str, str | bool | None] | None = None
    previous_version: str | None = None
    counts: dict[str, int] | None = None


class Predicate(ExportModel):
    name: str
    family: str
    domain: Literal["any"] | tuple[str, ...]
    range: Literal["any"] | tuple[str, ...]
    inverse: str | None = None
    description: str


class Scheme(ExportModel):
    id: str
    label: str
