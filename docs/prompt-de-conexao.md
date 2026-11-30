# Prompt de conexão

Cole o texto abaixo em um agente que consegue editar a própria configuração. Se o seu não consegue, ele indica o passo manual.

```text
Conecte-se ao servidor MCP da Anka Ontologia de Mercado.

Nome: anka-ontologia-mercado
URL: https://ontologia.ankatech.com.br/mcp
Transporte: HTTP (Streamable HTTP). Sem login.

1. Descubra qual cliente você é.
2. Adicione o servidor do jeito que o seu cliente faz: comando próprio ou arquivo de configuração.
   Mantenha os servidores que já existem. Não instale pacote nem baixe arquivo.
3. Se você não puder editar a própria configuração, diga ao usuário o passo manual:
   a seção do cliente dele em docs/conectar.md, no repositório da Anka Ontologia de Mercado.
4. Reinicie ou recarregue o cliente, se for preciso. Se só o usuário puder fazer isso, peça e espere.
5. Por fim, chame a ferramenta get_dataset_info do servidor e responda com a versão do dado
   (data_version) e o que a base cobre.
```
