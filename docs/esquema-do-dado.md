# Esquema do dado

Este documento descreve os arquivos do export da Anka Ontologia de Mercado, para quem os consome sem o servidor.

- **Licença do dado:** CC BY 4.0.
- **Crédito exigido:** Anka Ontologia de Mercado, Anka Tech, licença CC BY 4.0
- **Idioma:** o conteúdo e os ids estão em português do Brasil. Os nomes de campo estão em inglês. Os nomes de relação estão em português do Brasil, exceto os do vocabulário SKOS, como `broader` e `related`.

## Arquivos

O export é uma pasta com oito arquivos em UTF-8. `changes.jsonl` é opcional: um export 1.0.0 não o tem.

| Arquivo | Formato | Conteúdo |
| --- | --- | --- |
| `meta.json` | um objeto JSON | versões, licença, crédito e contagens |
| `concepts.jsonl` | um objeto JSON por linha | conceitos |
| `relations.jsonl` | um objeto JSON por linha | relações entre conceitos |
| `mappings.jsonl` | um objeto JSON por linha | ligações com vocabulários externos |
| `changes.jsonl` | um objeto JSON por linha | registro acumulado das mudanças de cada release; opcional |
| `predicates.json` | uma lista JSON | catálogo dos tipos de relação |
| `schemes.json` | uma lista JSON | esquemas de conceitos |
| `schema.json` | JSON | esquema dos outros sete arquivos |

Nos arquivos `.jsonl`, separe as linhas só por `\n`. Um texto pode conter outros separadores de linha do Unicode, como U+2028.

## Como ler as tabelas

- **Obrigatório:** o campo está sempre presente e não é `null`. Uma lista ou um texto obrigatório pode estar vazio quando a tabela diz.
- **Opcional:** o campo pode vir ausente ou `null`. Trate os dois casos do mesmo jeito.
- **Data:** um texto com a data.

## Versão do esquema

`schema_version` segue o versionamento semântico. Este documento descreve a versão maior 1.

- Um campo novo sobe a versão menor.
- Remover ou renomear um campo sobe a versão maior. Antes disso, um release traz o campo antigo e o novo juntos.
- Recuse um export com versão maior que você não conhece.
- Ignore os campos que você não conhece.
- Ignore a linha de `changes.jsonl` cujo `kind` você não conhece: um `kind` novo sobe a versão menor.

Histórico das versões menores:

- **1.1.0:** acrescenta `changes.jsonl`. Um export 1.0.0 não tem o arquivo, e quem lê deve tratá-lo como um registro vazio.

## `meta.json`

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `schema_version` | texto | versão semântica, como `1.0.0` | obrigatório |
| `data_version` | texto | identifica o release do dado pela data; é `unreleased` antes do primeiro release | obrigatório |
| `rules_version` | texto | versão das regras do dado | obrigatório |
| `license` | texto | licença do dado: CC BY 4.0 | obrigatório |
| `counts` | objeto | contagens do export; veja as chaves em `schema.json` | opcional |
| `credit` | texto | crédito exigido pela licença | opcional |

## `concept`

Cada linha de `concepts.jsonl` é um conceito. A chave é `id`.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `id` | texto | slug estável e único | obrigatório |
| `kind` | texto | `concept`, `segment`, `system`, `document` | obrigatório |
| `scheme` | texto | um `id` de `schemes.json`; um conceito de `kind` `document` não tem esquema | opcional |
| `prefLabel` | texto | nome preferido | obrigatório |
| `altLabels` | lista de textos | sinônimos | obrigatório; a lista pode ser vazia |
| `definition` | texto | definição | obrigatório; o texto pode ser vazio |
| `confidence` | texto | `verified`, `unverified` | obrigatório |
| `status` | texto | `current`, `retired` | obrigatório |
| `retired_at` | data | quando o conceito foi aposentado | opcional |
| `replaced_by` | texto | `id` do conceito que absorveu este numa fusão | opcional; só uma fusão preenche |
| `verified_at` | data | quando o conceito foi conferido | opcional |
| `sources` | lista de `source` | fontes do conceito | obrigatório; a lista pode ser vazia |

Um registro de norma pode trazer também estes campos:

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `legal_status` | texto | `in_force` (em vigor), `amended` (alterada), `revoked` (revogada), `in_consultation` (em consulta), `unknown` (situação desconhecida) | opcional |
| `valid_from` | data | início da vigência | opcional |
| `valid_until` | data | fim da vigência | opcional |
| `successor` | texto | `id` da norma sucessora | opcional |
| `official_text_url` | texto | URL do texto oficial | opcional |

## `source`

Uma fonte traz só o endereço e a data da consulta. O export não copia trecho da fonte.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `url` | texto | endereço da fonte | obrigatório |
| `checked_at` | data | quando a fonte foi consultada | obrigatório |

## `relation`

Cada linha de `relations.jsonl` é um fato dirigido: `subject` tem a relação `predicate` com `object`. A chave é o trio `subject`, `predicate`, `object`.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `subject` | texto | `id` de um conceito de `concepts.jsonl` | obrigatório |
| `predicate` | texto | nome de um tipo de relação | obrigatório |
| `object` | texto | `id` de um conceito de `concepts.jsonl` | obrigatório |
| `confidence` | texto | `sourced`, `unsourced` | obrigatório |
| `sources` | lista de `source` | fontes da relação | obrigatório; a lista pode ser vazia |
| `historical` | booleano | `true` quando a relação não vale mais | obrigatório |
| `valid_from` | data | início da validade | opcional |
| `valid_until` | data | fim da validade | opcional |

## `mapping`

Cada linha de `mappings.jsonl` liga um conceito a um termo de um vocabulário externo. A chave é o trio `subject`, `predicate`, `uri`.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `subject` | texto | `id` do conceito | obrigatório |
| `predicate` | texto | `exactMatch` (mesmo sentido), `closeMatch` (sentido próximo), `broadMatch` (o termo externo é mais amplo), `relatedMatch` (termo relacionado) | obrigatório |
| `uri` | texto | URI do termo externo | obrigatório |
| `vocabulary` | texto | nome do vocabulário externo | obrigatório |
| `term` | texto | termo no vocabulário externo | obrigatório |
| `sources` | lista de `source` | fontes da ligação | obrigatório; a lista pode ser vazia |

## `change`

Cada linha de `changes.jsonl` é uma mudança de uma entidade num release. O arquivo é acumulado desde o primeiro release e só cresce: uma linha publicada não é reescrita nem apagada, e corrigir uma linha errada é uma linha nova no release seguinte. A chave é `data_version` mais `kind` mais a chave da entidade (`concept`, `relation` ou `mapping`). O servidor devolve o registro pela ferramenta `list_changes`, no máximo 100 linhas por página.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `data_version` | texto | o release em que a mudança foi a público | obrigatório |
| `kind` | texto | `release`, `concept_added`, `concept_changed`, `concept_retired`, `relation_added`, `relation_changed`, `relation_removed`, `mapping_added`, `mapping_changed`, `mapping_removed` | obrigatório |
| `concept` | texto | `id` do conceito; nas linhas de conceito e de mapeamento | opcional |
| `relation` | objeto | `subject`, `predicate` e `object` da relação; nas linhas de relação | opcional |
| `mapping` | objeto | `subject` e `uri` do mapeamento; nas linhas de mapeamento | opcional |
| `fields` | lista de textos | os campos que mudaram; nas linhas `*_changed` e `concept_retired` | opcional |
| `before`, `after` | objeto | valor antigo e novo só dos campos curtos que mudaram, listados abaixo | opcional |
| `previous_version` | texto | o release anterior; `null` no primeiro; só na linha `release` | opcional |
| `counts` | objeto | quantas linhas de cada `kind` o release trouxe; só na linha `release` | opcional |

Campos curtos, com antes e depois: no conceito, `status`, `legal_status`, `valid_from`, `valid_until`, `successor`, `replaced_by` e `confidence`; na relação, `historical`, `confidence`, `valid_from` e `valid_until`; no mapeamento, `predicate`. Os outros campos, como `definition`, `altLabels` e `sources`, aparecem só pelo nome em `fields`; leia o valor atual no conceito.

Cada release, inclusive um sem mudança, tem uma linha `release`, que marca a versão. A relação removida não existe mais em `relations.jsonl`, por isso a linha guarda o trio `subject`, `predicate`, `object` inteiro. Uma linha de conceito sempre aponta um `id` do export, mesmo aposentado.

## `predicate`

`predicates.json` é uma lista no topo do arquivo. Cada item é um tipo de relação. A chave é `name`.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `name` | texto | nome do tipo de relação | obrigatório |
| `family` | texto | grupo do tipo de relação | obrigatório |
| `domain` | texto ou lista de textos | o que pode ser `subject`: `any`, ou uma lista com ids de `schemes.json` e `documento` | obrigatório |
| `range` | texto ou lista de textos | o que pode ser `object`: os mesmos valores de `domain` | obrigatório |
| `inverse` | texto | nome da relação lida no sentido contrário | opcional |
| `description` | texto | significado da relação | obrigatório |

Em `domain` e `range`, `documento` representa os conceitos sem esquema.

## `scheme`

`schemes.json` é uma lista no topo do arquivo. Cada item é um esquema. A chave é `id`.

| Campo | Tipo | Valores | Presença |
| --- | --- | --- | --- |
| `id` | texto | identificador do esquema | obrigatório |
| `label` | texto | nome do esquema | obrigatório |

## Regras de leitura

### Identidade e aposentadoria

- Um `id` é estável. Ele nunca é reaproveitado.
- Um conceito aposentado continua no dado, com `status` `retired`.
- Quando uma fusão aposenta um conceito, `replaced_by` aponta o substituto. Em outros casos, o campo vem ausente ou `null`.

### Confiança

- `verified`: o conteúdo é confiável e tem fonte externa.
- `unverified`: o conceito não foi conferido, mesmo que tenha fontes.
- `sourced`: a relação tem fonte externa.
- `unsourced`: a relação não tem fonte externa.

### O que é vigente

- Um conceito é vigente quando `status` é `current` e `legal_status` não é `revoked`.
- Uma relação é vigente, vista de uma das pontas, quando `historical` é `false` e o conceito da outra ponta é vigente.

### Relações calculadas

O export não grava a relação inversa nem a relação herdada pela hierarquia. Calcule as duas.

**Inversa.** Leia a relação a partir de `object` e use o nome em `inverse`, quando houver.

**Herança.** O servidor calcula assim:

1. Os pais de um conceito são os objetos das relações `e_instancia_de`. Também são pais os objetos de `broader`, quando as duas pontas têm o mesmo `scheme`.
2. O conceito herda as relações que saem dos ancestrais.
3. Estas relações não são herdadas: `e_instancia_de`, `broader`, `narrower`, `related`, `exactMatch`, `closeMatch`, `broadMatch` e `relatedMatch`.
4. Uma relação do próprio conceito com o mesmo `predicate` e `object` prevalece sobre a herdada.
5. Entre dois ancestrais com a mesma relação, vale o mais próximo.
6. Na consulta padrão, o servidor sobe só por vínculos vigentes e mostra só as relações vigentes.
