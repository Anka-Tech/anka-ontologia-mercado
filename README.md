# Anka Ontologia de Mercado

A Anka Ontologia de Mercado é um servidor MCP sobre o mercado financeiro brasileiro. Ele responde o que é um conceito, um segmento, um sistema ou um documento, quais são os sinônimos e as fontes, e como esses itens se relacionam. O conteúdo está em português do Brasil. A base não traz cotações, preços, séries de mercado nem o texto integral das normas. Ela também não cobre tudo: quando um termo não aparece, isso não prova que ele não existe.

## URL do servidor

```text
https://ontologia.ankatech.com.br/mcp
```

Transporte HTTP (Streamable HTTP), sem login.

## Como conectar

- **claude.ai e ChatGPT:** adicione a URL como servidor MCP personalizado. Veja os passos em [Como conectar](docs/conectar.md).
- **Claude Code:**

  ```bash
  claude mcp add --transport http anka-ontologia-mercado https://ontologia.ankatech.com.br/mcp
  ```

- **Claude Desktop, Cursor, VS Code, Codex e Gemini CLI:** veja o passo de cada um em [Como conectar](docs/conectar.md).
- **Servidor local, em stdio:** `uvx anka-ontologia-mercado`, ou o plugin do Claude Code (`/plugin marketplace add Anka-Tech/anka-ontologia-mercado`). O servidor local consulta `pypi.org` uma vez por sessão, para avisar de versão nova. Veja [Servidor local](docs/conectar.md#servidor-local).
- **Sem ler documentação:** cole no seu agente o [prompt de conexão](docs/prompt-de-conexao.md).

## Ferramentas

| Ferramenta | Pergunta que responde |
| --- | --- |
| `search_concepts` | Quais conceitos têm este nome ou sinônimo? |
| `get_concept` | O que é este conceito, quais são as fontes e com o que ele se relaciona? |
| `list_relations` | Quais são as relações deste conceito, por direção ou por tipo? |
| `get_dataset_info` | O que a base cobre, em que versão está e sob qual licença? |
| `list_changes` | O que mudou no dado desde a versão em que guardei uma resposta? |
| `send_feedback` | Como aviso que uma resposta está errada ou que falta algo? |

Por padrão, as respostas trazem só o que é vigente. Com `include_history`, as quatro ferramentas de consulta que o aceitam (`search_concepts`, `get_concept`, `list_relations` e `get_dataset_info`) incluem também conceitos aposentados, normas revogadas e relações históricas. `list_changes` não usa `include_history`: o registro de mudanças já traz os conceitos aposentados e as relações removidas.

**Resposta guardada envelhece.** Guarde o `data_version` (vem de `get_dataset_info` e de `list_changes`) junto da resposta. Antes de reutilizá-la numa versão posterior do dado, chame `list_changes` com `since=<esse data_version>`: ela devolve só o que mudou depois, por conceito, tipo de mudança e página (`limit` de 1 a 100, `offset`). Sem `since`, devolve o registro inteiro. Um `registry_from` nulo quer dizer que ainda não há registro, não que nada mudou.

`send_feedback` é a única ferramenta que não é só de leitura: ela registra o seu texto no log do servidor e não altera a base. O servidor também registra os termos que não encontra. **Não inclua dado pessoal** no feedback nem nas consultas.

## Usar o dado sem o servidor

Os arquivos do export ficam em `data/`. O [esquema do dado](docs/esquema-do-dado.md) descreve cada arquivo e cada campo.

## Termos e privacidade

- [Termos de Uso](docs/legal/TERMS.md)
- [Política de Privacidade](docs/legal/PRIVACY.md)

## Licenças e crédito

- **Dado** (`data/`): [CC BY 4.0](LICENSE-DATA).
- **Código:** [Apache-2.0](LICENSE).

Ao usar o dado, dê este crédito:

> Anka Ontologia de Mercado, Anka Tech, licença CC BY 4.0
