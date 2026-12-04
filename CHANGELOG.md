# Registro de mudanças

Uma entrada por release, a mais nova no topo. O mesmo texto vai ao GitHub Release da tag. Seção sem mudança não aparece.

## v2026.12.4 — 2026-12-04

### Versão e data

Versão: `v2026.12.4`

Data: 2026-12-04

### Dado

Total no dado: 847 conceitos, 2.262 relações, 18 mapeamentos, 53 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 14
- `concept_changed`: 27
- `relation_added`: 24

**Conceitos adicionados**

- `comunicado-conjunto-oncd-nsa-e-cisa-sobre-capacidades-criptograficas-2026-12-02` — Comunicado conjunto ONCD, NSA e CISA sobre capacidades criptográficas (2026-12-02)
- `criptografia` — Criptografia
- `criptografia-pos-quantica` — Criptografia pós-quântica
- `declaracao-conjunta-de-empresas-de-tecnologia-sobre-a-transicao-para-criptografia-pos-quantica-2026-12-02` — Declaração conjunta de empresas de tecnologia sobre a transição para criptografia pós-quântica (2026-12-02)
- `executive-order-14412-estados-unidos` — Executive Order 14412 (Estados Unidos)
- `fips-203` — FIPS 203
- `fips-204` — FIPS 204
- `fips-205` — FIPS 205
- `instrucao-normativa-iti-35-2026` — Instrução Normativa ITI 35/2026
- `iti-instituto-nacional-de-tecnologia-da-informacao` — ITI (Instituto Nacional de Tecnologia da Informação)
- `nist-ir-8547` — NIST IR 8547
- `nist-national-institute-of-standards-and-technology` — NIST (National Institute of Standards and Technology)
- `olinda` — Olinda
- `sgs-sistema-gerenciador-de-series-temporais` — SGS (Sistema Gerenciador de Séries Temporais)

**Conceitos alterados**

- `abnt-associacao-brasileira-de-normas-tecnicas` — ABNT (Associação Brasileira de Normas Técnicas)
- `acreditacao-de-organismo-de-certificacao` — Acreditação de organismo de certificação
- `certificacao-de-sistema-de-gestao` — Certificação de sistema de gestão
- `certificado-icp-brasil` — Certificado ICP-Brasil
- `cgcre-coordenacao-geral-de-acreditacao-do-inmetro` — Cgcre (Coordenação Geral de Acreditação do Inmetro)
- `circular-susep-637-2021` — Circular SUSEP 637/2021
- `iec-international-electrotechnical-commission` — IEC (International Electrotechnical Commission)
- `iso-22300-2025` — ISO 22300:2025
- `iso-22301-2019` — ISO 22301:2019
- `iso-22301-2019-amd-1-2024` — ISO 22301:2019/Amd 1:2024
- `iso-22313-2020` — ISO 22313:2020
- `iso-31000-2018` — ISO 31000:2018
- `iso-iec-20000-1-2018` — ISO/IEC 20000-1:2018
- `iso-iec-27000-2026` — ISO/IEC 27000:2026
- `iso-iec-27001-2022` — ISO/IEC 27001:2022
- `iso-iec-27001-2022-amd-1-2024` — ISO/IEC 27001:2022/Amd 1:2024
- `iso-iec-27002-2022` — ISO/IEC 27002:2022
- `iso-iec-27005-2022` — ISO/IEC 27005:2022
- `iso-iec-27017-2026` — ISO/IEC 27017:2026
- `iso-iec-27018-2025` — ISO/IEC 27018:2025
- `iso-iec-27031-2025` — ISO/IEC 27031:2025
- `iso-iec-27035-gestao-de-incidentes-de-seguranca-da-informacao` — ISO/IEC 27035 (gestão de incidentes de segurança da informação)
- `iso-iec-27701-2025` — ISO/IEC 27701:2025
- `iso-international-organization-for-standardization` — ISO (International Organization for Standardization)
- `norma-de-requisitos-e-norma-de-diretriz-tipo-a-e-tipo-b` — Norma de requisitos e norma de diretriz (Tipo A e Tipo B)
- `open-finance` — Open Finance
- `ptax` — PTAX

### Ferramentas e contrato

- As ferramentas, os campos e os predicados continuam os mesmos; nada quebra cliente.
- Entra o tema criptografia: o conceito geral e o de criptografia pós-quântica, o ITI e o NIST, a IN ITI 35/2026, os padrões FIPS 203, 204 e 205, o NIST IR 8547, a Executive Order 14412 e dois comunicados de 2026-12-02. Entram também o SGS e o Olinda, sistemas de dados do Banco Central. A PTAX ganha definição e fontes revistas, e as normas ISO e IEC de gestão têm fontes, confiança e data de verificação revistas.

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-03`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.4` estiver no PyPI.

## v2026.12.3 — 2026-12-03

### Versão e data

Versão: `v2026.12.3`

Data: 2026-12-03

### Dado

Total no dado: 833 conceitos, 2.238 relações, 18 mapeamentos, 53 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 25
- `relation_added`: 32

**Conceitos adicionados**

- `eliminacao-e-conservacao-de-dados-pessoais` — Eliminação e conservação de dados pessoais
- `guarda-das-informacoes-de-conhecimento-de-funcionarios-parceiros-e-prestadores-de-pld-ft-circular-3-978-art-67-ii` — Guarda das informações de conhecimento de funcionários, parceiros e prestadores de PLD/FT (Circular 3.978, art. 67, II)
- `guarda-das-informacoes-de-conhecimento-do-cliente-de-pld-ft-circular-3-978-art-67-i` — Guarda das informações de conhecimento do cliente de PLD/FT (Circular 3.978, art. 67, I)
- `guarda-de-cadastro-e-registros-de-pld-ft-lei-9-613` — Guarda de cadastro e registros de PLD/FT (Lei 9.613)
- `guarda-de-dados-dos-mecanismos-de-acompanhamento-e-controle-de-baas-resolucao-conjunta-16-capitulo-vii` — Guarda de dados dos mecanismos de acompanhamento e controle de BaaS (Resolução Conjunta 16, Capítulo VII)
- `guarda-de-documentos-de-baas-apos-a-extincao-do-contrato` — Guarda de documentos de BaaS após a extinção do contrato
- `guarda-de-documentos-de-pld-ft-a-disposicao-do-banco-central-circular-3-978-art-66` — Guarda de documentos de PLD/FT à disposição do Banco Central (Circular 3.978, art. 66)
- `guarda-de-registros-da-in-bcb-32-pix` — Guarda de registros da IN BCB 32 (Pix)
- `guarda-de-registros-de-pld-ft-por-quem-nao-tem-regulador-coaf` — Guarda de registros de PLD/FT por quem não tem regulador (COAF)
- `guarda-do-contrato-de-pld-ft-a-disposicao-do-banco-central-circular-3-978-art-66-1o` — Guarda do contrato de PLD/FT à disposição do Banco Central (Circular 3.978, art. 66, § 1º)
- `guarda-do-dossie-de-operacao-suspeita-de-pld-ft-circular-3-978-art-67-iv` — Guarda do dossiê de operação suspeita de PLD/FT (Circular 3.978, art. 67, IV)
- `guarda-dos-registros-de-operacoes-de-pld-ft-circular-3-978-art-67-iii` — Guarda dos registros de operações de PLD/FT (Circular 3.978, art. 67, III)
- `instrucao-normativa-bcb-32-2020` — Instrução Normativa BCB 32/2020
- `lei-10-406-2002-codigo-civil` — Lei 10.406/2002 (Código Civil)
- `lei-5-172-1966-codigo-tributario-nacional` — Lei 5.172/1966 (Código Tributário Nacional)
- `lei-8-078-1990-codigo-de-defesa-do-consumidor` — Lei 8.078/1990 (Código de Defesa do Consumidor)
- `manual-operacional-do-dict` — Manual Operacional do DICT
- `prazo-de-decadencia-e-prescricao-do-credito-tributario` — Prazo de decadência e prescrição do crédito tributário
- `prazo-de-prescricao-por-fato-do-produto-ou-do-servico` — Prazo de prescrição por fato do produto ou do serviço
- `prazo-geral-de-prescricao-civil` — Prazo geral de prescrição civil
- `registro-das-operacoes-de-tratamento-de-dados-pessoais` — Registro das operações de tratamento de dados pessoais
- `registro-de-incidente-de-seguranca-com-dados-pessoais` — Registro de incidente de segurança com dados pessoais
- `resolucao-bcb-119-2021` — Resolução BCB 119/2021
- `resolucao-cd-anpd-15-2024` — Resolução CD/ANPD 15/2024
- `resolucao-coaf-36-2021` — Resolução COAF 36/2021

### Ferramentas e contrato

- As ferramentas, os campos e os predicados continuam os mesmos; nada quebra cliente.
- Entram os prazos de guarda de registros como conceitos consultáveis, um por obrigação, com sujeito obrigado, prazo e termo inicial na definição, ligados à norma por `exige`. As normas de prescrição e decadência (CTN, Código Civil, CDC) entram como referência de prazo, ligadas por `define`.

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-02`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.3` estiver no PyPI.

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
