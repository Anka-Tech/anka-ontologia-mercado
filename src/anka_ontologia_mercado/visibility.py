from anka_ontologia_mercado.models import Concept, Relation


def is_current_concept(concept: Concept) -> bool:
    return concept.status == "current" and concept.legal_status != "revoked"


def is_current_relation(relation: Relation, other_end: Concept) -> bool:
    return not relation.historical and is_current_concept(other_end)
