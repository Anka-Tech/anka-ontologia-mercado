---
name: brazilian-market-ontology
description: Look up Brazilian financial market terms, acronyms, norms, instruments, participants, systems and segments in the Anka Ontologia de Mercado knowledge base, with definitions, synonyms, sources and relations (content in Portuguese). Use when the user asks what a Brazilian market term means or how items relate, for example CDB, Selic, a CVM resolution or a type of fund. Do not use for quotes, prices, market series, real-time data or the full text of a norm.
---

# Brazilian market ontology

A read-only knowledge base about the Brazilian financial market, served by the anka-ontologia-mercado MCP server. Its content is written in Brazilian Portuguese.

## When to use it

Use it when the user asks about a term, acronym, norm, instrument, participant, system or segment of the Brazilian financial market: what it is, which synonyms and sources it has, and how it relates to other items.

Do not use it for quotes, prices, market series, real-time data or the full text of a norm. The base holds definitions and sources, not market data.

## Order of calls

1. `search_concepts` to find the term. Use the id of the best match in the next calls.
2. `get_concept` for the definition and the sources.
3. `list_relations` to navigate to related concepts. Narrow the result with `direction` and `predicate`.
4. `get_dataset_info` for what the base covers and which data version it is on.
5. `list_changes` with `since` set to a saved data version, to check whether a saved answer is still current.
6. `send_feedback` only when the user asks to send feedback. Never send it on your own initiative.

Save the data version with every answer you keep. Only `get_dataset_info` and `list_changes` return it.

## Defaults

- A default query returns only what is current. Pass `include_history=true` to also get retired concepts, revoked norms and historical relations.
- `omitted_non_current` is how many items the default left out. If it is above zero and the question is about the past or about something revoked, repeat the call with `include_history=true`.

## When nothing is found

A `not_found` status is a fact about the base: it returned nothing for that term. It does not prove that the term does not exist. Say that the base has no match, try a synonym or the full name, and do not invent a definition.

## A good answer

- Cites the source the concept carries.
- Says that the content of the base is in Portuguese, and explains it in the language of the user.
- Answers in the language of the user.
- Separates what the base says from what you add from general knowledge.
