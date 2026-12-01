from dataclasses import dataclass

from anka_ontologia_mercado.dataset import Dataset
from anka_ontologia_mercado.models import Change


@dataclass(frozen=True)
class ChangePage:
    items: tuple[Change, ...]
    total: int
    next_offset: int | None


def known_versions(dataset: Dataset) -> tuple[str, ...]:
    return tuple(change.data_version for change in dataset.changes if change.kind == "release")


def registry_from(dataset: Dataset) -> str | None:
    versions = known_versions(dataset)
    return versions[0] if versions else None


def is_known_version(dataset: Dataset, version: str) -> bool:
    return version == dataset.meta.data_version or version in known_versions(dataset)


def query_changes(
    dataset: Dataset,
    since: str | None,
    kind: str | None,
    concept_id: str | None,
    limit: int,
    offset: int,
) -> ChangePage:
    matching = sorted(
        (
            change
            for change in dataset.changes
            if (since is None or change.data_version > since)
            and (kind is None or change.kind == kind)
            and (concept_id is None or _mentions(change, concept_id))
        ),
        key=lambda change: change.data_version,
    )
    end = offset + limit
    return ChangePage(
        items=tuple(matching[offset:end]),
        total=len(matching),
        next_offset=end if end < len(matching) else None,
    )


def _mentions(change: Change, concept_id: str) -> bool:
    return (
        change.concept == concept_id
        or (change.relation is not None and concept_id in (change.relation.subject, change.relation.object))
        or (change.mapping is not None and change.mapping.subject == concept_id)
    )
