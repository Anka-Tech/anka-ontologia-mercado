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
- **Sem ler documentação:** cole no seu agente o [prompt de conexão](docs/prompt-de-conexao.md).

## Ferramentas

| Ferramenta | Pergunta que responde |
| --- | --- |
| `search_concepts` | Quais conceitos têm este nome ou sinônimo? |
| `get_concept` | O que é este conceito, quais são as fontes e com o que ele se relaciona? |
| `list_relations` | Quais são as relações deste conceito, por direção ou por tipo? |
| `get_dataset_info` | O que a base cobre, em que versão está e sob qual licença? |
| `send_feedback` | Como aviso que uma resposta está errada ou que falta algo? |

Por padrão, as respostas trazem só o que é vigente. Com `include_history`, as quatro ferramentas de consulta incluem também conceitos aposentados, normas revogadas e relações históricas.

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
