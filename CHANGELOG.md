# Registro de mudanças

Uma entrada por release, a mais nova no topo. O mesmo texto vai ao GitHub Release da tag. Seção sem mudança não aparece.

## v2026.12.2 — 2026-12-02

### Versão e data

Versão: `v2026.12.2`

Data: 2026-12-02

### Dado

Total no dado: 808 conceitos, 2.206 relações, 18 mapeamentos, 53 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 26
- `concept_changed`: 2
- `relation_added`: 41
- `relation_removed`: 4

**Conceitos adicionados**

- `constituicao-federal-de-1988` — Constituição Federal de 1988
- `controlador-de-dados-pessoais` — Controlador de dados pessoais
- `dado-anonimizado` — Dado anonimizado
- `dado-pessoal` — Dado pessoal
- `dado-pessoal-sensivel` — Dado pessoal sensível
- `decreto-12-975-2026` — Decreto 12.975/2026
- `decreto-8-771-2016` — Decreto 8.771/2016
- `decreto-9-936-2019` — Decreto 9.936/2019
- `emenda-constitucional-115-2022` — Emenda Constitucional 115/2022
- `encarregado-pelo-tratamento-de-dados-pessoais` — Encarregado pelo tratamento de dados pessoais
- `incidente-de-seguranca-com-dados-pessoais` — Incidente de segurança com dados pessoais
- `lei-12-414-2011-cadastro-positivo` — Lei 12.414/2011 (Cadastro Positivo)
- `lei-13-853-2019` — Lei 13.853/2019
- `lei-14-010-2020` — Lei 14.010/2020
- `lei-14-460-2022` — Lei 14.460/2022
- `lei-15-352-2026` — Lei 15.352/2026
- `lei-complementar-105-2001` — Lei Complementar 105/2001
- `lei-complementar-166-2019` — Lei Complementar 166/2019
- `operador-de-dados-pessoais` — Operador de dados pessoais
- `registro-de-acesso-a-aplicacoes-de-internet` — Registro de acesso a aplicações de internet
- `resolucao-bcb-493-2025-med-2-0` — Resolução BCB 493/2025 (MED 2.0)
- `resolucao-cmn-4-658-2018` — Resolução CMN 4.658/2018
- `resolucao-cmn-4-737-2019` — Resolução CMN 4.737/2019
- `resolucao-conjunta-1-2020-open-finance` — Resolução Conjunta 1/2020 (Open Finance)
- `resolucao-conjunta-6-2023` — Resolução Conjunta 6/2023
- `titular-de-dados-pessoais` — Titular de dados pessoais

**Conceitos alterados**

- `anpd` — ANPD
- `lgpd` — LGPD

### Ferramentas e contrato

- As ferramentas e os campos continuam os mesmos; nada quebra cliente.
- Predicado novo `regulamenta` (inverso `regulamentada_por`): a norma detalha ou executa a norma do alvo, de hierarquia maior, que ela diz regulamentar ou cumprir.
- Quatro relações que eram `related` passam a `regulamenta`; por isso aparecem como removidas e adicionadas.

### Esquema e regras

Esquema: de 1.1.0 para 1.2.0

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-01`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.2` estiver no PyPI.

## v2026.12.1 — 2026-12-01

### Versão e data

Versão: `v2026.12.1`

Data: 2026-12-01

### Dado

Total no dado: 782 conceitos, 2.169 relações, 18 mapeamentos, 52 predicados, 8 esquemas.

### Ferramentas e contrato

- Ferramenta nova `list_changes`: filtros `since` (exclusivo), `kind` e `concept`; `limit` de 1 a 100, padrão 50; `offset` e `next_offset`; status `unknown_version` e `unknown_kind`.
- Campo novo `last_release_changes` no `get_dataset_info`.
- Arquivo novo `changes.jsonl`.
- Nada quebra cliente.

### Esquema e regras

Esquema: de 1.0.0 para 1.1.0

Regras: de 1 para 3

## v2026.11.30 — 2026-11-30

### Versão e data

Versão: `v2026.11.30`

Data: 2026-11-30

### Dado

Primeiro release. Total no dado: 782 conceitos, 2.169 relações, 18 mapeamentos, 52 predicados, 8 esquemas.

### Ferramentas e contrato

Ferramentas: `search_concepts`, `get_concept`, `list_relations`, `get_dataset_info` e `send_feedback`.

### Esquema e regras

Esquema: 1.0.0

Regras: 1

### Infra percebida pelo usuário

- Endpoint: `https://ontologia.ankatech.com.br/mcp`, com limite de 300 pedidos a cada 5 minutos por IP.
- Licenças: Apache 2.0 (código) e CC BY 4.0 (dado).

### Como atualizar

Primeiro release: não há versão anterior. Para conectar, veja `docs/conectar.md`.
