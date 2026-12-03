# Anka Ontologia de Mercado (remote plugin)

This plugin connects Claude to the hosted Anka Ontologia de Mercado MCP server, a read-only knowledge base about the Brazilian financial market. It answers what a concept, segment, system or document is, which synonyms and sources it has, and how these items relate. The content is written in Brazilian Portuguese. It does not provide quotes, prices, market series, real-time data or the full text of the norms.

## What it registers

- One remote MCP server named `anka-ontologia-mercado`, reached over HTTP, with six tools: `search_concepts`, `get_concept`, `list_relations`, `get_dataset_info`, `list_changes` and `send_feedback`.
- One skill, `brazilian-market-ontology`, that teaches the order of the calls, the defaults for current and historical items, and how to read an empty result.

## What it runs and sends

The plugin runs nothing on your machine: it has no command, script, hook or package launcher. Every query goes to the Anka server, which answers from the knowledge base. No sign-in is required. When you ask Claude to send feedback, the text of that feedback is sent to the same server.

## Privacy, terms and support

- [Privacy policy](https://github.com/Anka-Tech/anka-ontologia-mercado/blob/main/docs/legal/PRIVACY.md)
- [Terms of service](https://github.com/Anka-Tech/anka-ontologia-mercado/blob/main/docs/legal/TERMS.md)
- [Support](https://github.com/Anka-Tech/anka-ontologia-mercado/issues)

## License

Apache License 2.0. See the LICENSE file in this folder.
