# Anka Ontologia de Mercado

Servidor MCP local sobre o mercado financeiro brasileiro, com o dado embutido. Ele responde o que é um conceito, um segmento, um sistema ou um documento, quais são os sinônimos e as fontes, e como esses itens se relacionam. O conteúdo está em português do Brasil. A base não traz cotações, preços, séries de mercado nem o texto integral das normas, e não cobre tudo: quando um termo não aparece, isso não prova que ele não existe.

## Usar

Rode o servidor em stdio, sem instalar nada:

```bash
uvx anka-ontologia-mercado
```

O wheel já leva o dado. A versão do pacote é a versão do dado: `2026.12.1` é o dado de `2026-12-01`. Uma correção de código sobre o mesmo dado leva o sufixo `.postN`.

Para registrar o servidor no Claude Code:

```bash
claude mcp add anka-ontologia-mercado -- uvx anka-ontologia-mercado
```

Ou pelo plugin:

```text
/plugin marketplace add Anka-Tech/anka-ontologia-mercado
/plugin install anka-ontologia-mercado@anka-tech
```

## Ferramentas

| Ferramenta | Pergunta que responde |
| --- | --- |
| `search_concepts` | Quais conceitos têm este nome ou sinônimo? |
| `get_concept` | O que é este conceito, quais são as fontes e com o que ele se relaciona? |
| `list_relations` | Quais são as relações deste conceito, por direção ou por tipo? |
| `get_dataset_info` | O que a base cobre, em que versão está e sob qual licença? |
| `list_changes` | O que mudou no dado desde a versão em que guardei uma resposta? |
| `send_feedback` | Como aviso que uma resposta está errada ou que falta algo? |

## Aviso de versão nova

Na primeira chamada de `get_dataset_info`, o servidor local consulta `pypi.org` uma vez por sessão, com limite de 2 segundos, para saber se há uma versão mais nova do pacote. Se houver, a resposta traz `package_update` com a versão instalada, a mais nova e o comando de atualização. Sem rede ou em qualquer falha da consulta, o campo vem vazio e o resto da resposta não muda.

## Licenças

- **Dado:** [CC BY 4.0](https://github.com/Anka-Tech/anka-ontologia-mercado/blob/main/LICENSE-DATA).
- **Código:** [Apache-2.0](https://github.com/Anka-Tech/anka-ontologia-mercado/blob/main/LICENSE).

Ao usar o dado, dê este crédito:

> Anka Ontologia de Mercado, Anka Tech, licença CC BY 4.0

Código, documentação e termos de uso estão no [repositório](https://github.com/Anka-Tech/anka-ontologia-mercado).
