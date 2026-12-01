# Como conectar

| Dado | Valor |
| --- | --- |
| Nome do servidor | `anka-ontologia-mercado` |
| URL | `https://ontologia.ankatech.com.br/mcp` |
| Transporte | HTTP (Streamable HTTP) |
| Login | nenhum |

Use a URL exatamente como está.

**Resposta 429.** Neste servidor, ela significa limite de pedidos. Aguarde alguns minutos e tente de novo.

Se o seu agente edita a própria configuração, cole nele o [prompt de conexão](prompt-de-conexao.md).

Para testar a conexão, peça: "Chame a ferramenta `get_dataset_info` do servidor `anka-ontologia-mercado`". Para testar o registro de mudanças, peça: "Chame a ferramenta `list_changes` do servidor `anka-ontologia-mercado`".

Guarde o `data_version` junto de cada resposta que você reutilizar. Antes de reutilizá-la depois de um release novo, chame `list_changes` com `since=<data_version em que você guardou a resposta>`: ela devolve só o que mudou depois. Sem `since`, devolve o registro inteiro, até 100 linhas por página (`limit` e `offset`).

**Versões do protocolo MCP.** O servidor responde à revisão 2026-07-28 e às revisões 2024-11-05, 2025-03-26, 2025-06-18 e 2025-11-25. Um cliente em qualquer uma delas pode se conectar.

Destinos: [claude.ai](#claudeai) · [ChatGPT](#chatgpt) · [Claude Code](#claude-code) · [Claude Desktop](#claude-desktop) · [Cursor](#cursor) · [VS Code](#vs-code) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [Servidor local](#servidor-local)

Os menus e comandos abaixo foram conferidos na documentação de cada cliente em 27/11/2026. Eles podem mudar.

## claude.ai

**Plano Free, Pro, Max ou Ultra**

1. Abra **Customize > Connectors**.
2. Clique em **+ Add** e em **Add custom connector**.
3. Informe o nome `anka-ontologia-mercado` e a URL `https://ontologia.ankatech.com.br/mcp`. Clique em **Continue**.
4. Em **Authentication**, escolha **No sign in**. Clique em **Add**.

No plano Free, você pode ter um conector personalizado.

**Plano Team ou Enterprise**

1. Um Owner abre **Organization settings > Connectors** e escolhe **Add > Custom > Web**. No Enterprise, quem tem permissão para gerenciar as bibliotecas também pode.
2. Essa pessoa informa o nome `anka-ontologia-mercado` e a URL `https://ontologia.ankatech.com.br/mcp`, avança com **Continue**, escolhe **No sign in** e clica em **Add**.
3. Cada membro abre **Customize > Connectors** e clica em **Connect** no conector.

Em uma conversa, ligue o conector pelo botão **+ > Connectors**.

**Protocolo:** as páginas citadas não informam suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) e [Add a connector that isn't in the directory](https://claude.com/docs/connectors/custom/add-unlisted).

## ChatGPT

Adicione o servidor pelo ChatGPT na web. Você não precisa ligar o Developer Mode.

1. Abra [chatgpt.com/plugins](https://chatgpt.com/plugins).
2. Clique no botão **+** e em **Add custom MCP server**.
3. Informe o nome `anka-ontologia-mercado`. Em **Connection**, preencha **Server URL** com `https://ontologia.ankatech.com.br/mcp`.
4. Na autenticação, escolha **No authentication**.
5. Leia o aviso de risco e marque **I understand and want to continue**.
6. Clique em **Create as a plugin** e instale o plugin criado.
7. Em uma conversa nova, digite `@` e escolha o plugin.

**Planos**

- A ajuda do ChatGPT informa conexão com servidor MCP personalizado, com suporte completo, nos planos Business e Enterprise/Edu.
- No Business, só administradores e owners criam o plugin. No Enterprise/Edu, também os membros que um administrador autorizar.
- No Pro, a conexão é só de leitura. Por isso `send_feedback`, que grava, pode não funcionar.
- A página não cita os planos Free e Plus.

**Protocolo:** as páginas citadas não informam suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [Ajuda do ChatGPT sobre servidores MCP personalizados](https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt), [Add custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server) e [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt).

## Claude Code

Rode no terminal:

```bash
claude mcp add --transport http anka-ontologia-mercado https://ontologia.ankatech.com.br/mcp
```

O comando vale só para você, no projeto atual. Para valer em todos os seus projetos, acrescente `--scope user`.

Confira com `claude mcp get anka-ontologia-mercado`. Dentro de uma sessão, use `/mcp`. Se as ferramentas não aparecerem, abra uma sessão nova.

**Protocolo:** a documentação informa suporte à revisão 2026-07-28 a partir da versão 2.1.232. Em sessões que não buscam feature flags, a partir da 2.1.274.

**Documentação, conferida em 27/11/2026:** [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp).

## Claude Desktop

O Claude Desktop usa os conectores da sua conta Claude. Não edite o arquivo `claude_desktop_config.json`: ele serve para servidores locais.

**Plano Free, Pro, Max ou Ultra**

1. Abra **Customize > Connectors**.
2. Clique em **+ Add** e em **Add custom connector**.
3. Informe o nome `anka-ontologia-mercado` e a URL `https://ontologia.ankatech.com.br/mcp`. Clique em **Continue**.
4. Em **Authentication**, escolha **No sign in**. Clique em **Add**.

No plano Free, você pode ter um conector personalizado.

**Plano Team ou Enterprise**

1. Um Owner abre **Organization settings > Connectors** e escolhe **Add > Custom > Web**.
2. Essa pessoa informa o nome `anka-ontologia-mercado` e a URL `https://ontologia.ankatech.com.br/mcp`, avança com **Continue**, escolhe **No sign in** e clica em **Add**.
3. Cada membro abre **Customize > Connectors** e clica em **Connect** no conector.

**Protocolo:** a página citada não informa suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Cursor

Crie ou edite `.cursor/mcp.json` no projeto. Para valer em todos os projetos, use `~/.cursor/mcp.json`.

```json
{
  "mcpServers": {
    "anka-ontologia-mercado": {
      "url": "https://ontologia.ankatech.com.br/mcp"
    }
  }
}
```

Se o arquivo já tem outros servidores, acrescente só a entrada nova dentro de `mcpServers`. Você liga e desliga o servidor na página **Customize**. Se ele não aparecer, reinicie o Cursor.

**Protocolo:** a página citada não informa suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [Model Context Protocol (MCP) no Cursor](https://cursor.com/docs/mcp).

## VS Code

Estas instruções valem para o Copilot. Selecione **Copilot** em **Session Target**.

**Pela interface**

1. Rode **Chat: Open Customizations** e abra **MCP Servers**.
2. No grupo **User**, clique em **Add Server** (**+**).
3. Escolha **HTTP** e informe a URL `https://ontologia.ankatech.com.br/mcp`.
4. Use o id `anka-ontologia-mercado`.
5. Escolha **Global** e depois **Copilot Global**.

**Pelo arquivo**

Edite `~/.copilot/mcp-config.json`. Se a variável `COPILOT_HOME` estiver definida, o arquivo é `$COPILOT_HOME/mcp-config.json`.

```json
{
  "mcpServers": {
    "anka-ontologia-mercado": {
      "type": "http",
      "url": "https://ontologia.ankatech.com.br/mcp",
      "tools": ["*"]
    }
  }
}
```

**Formato antigo.** O arquivo `.vscode/mcp.json`, com a chave `servers`, pertence ao harness Local. Esse harness está descontinuado e [sai em fevereiro de 2027](https://code.visualstudio.com/docs/agents/run/agent-harnesses). Se você ainda o usa:

```json
{
  "servers": {
    "anka-ontologia-mercado": {
      "type": "http",
      "url": "https://ontologia.ankatech.com.br/mcp"
    }
  }
}
```

**Protocolo:** as páginas citadas não informam suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) e [Add and use MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers).

## Codex

Rode no terminal:

```bash
codex mcp add anka-ontologia-mercado --url https://ontologia.ankatech.com.br/mcp
```

Ou edite `~/.codex/config.toml`. Em um projeto confiável, pode ser `.codex/config.toml`.

```toml
[mcp_servers.anka-ontologia-mercado]
url = "https://ontologia.ankatech.com.br/mcp"
```

Confira com `codex mcp list` ou, dentro do Codex, com `/mcp`. A CLI, a extensão de IDE e o app ChatGPT para desktop compartilham essa configuração no mesmo computador.

**Protocolo:** a página citada não informa suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [Model Context Protocol no Codex](https://learn.chatgpt.com/docs/extend/mcp).

## Gemini CLI

Em 18/06/2026, o Antigravity CLI substituiu o Gemini CLI para usuários sem pagamento e do Google One. Se é o seu caso, siga a nota sobre o Antigravity CLI no fim desta seção.

Rode no terminal:

```bash
gemini mcp add --transport http anka-ontologia-mercado https://ontologia.ankatech.com.br/mcp
```

O comando grava em `.gemini/settings.json`, no projeto atual. Para gravar em `~/.gemini/settings.json`, acrescente `--scope user`.

Ou edite o `settings.json`:

```json
{
  "mcpServers": {
    "anka-ontologia-mercado": {
      "httpUrl": "https://ontologia.ankatech.com.br/mcp"
    }
  }
}
```

Confira com `gemini mcp list`.

**Antigravity CLI.** Edite `~/.gemini/config/mcp_config.json`, ou `.agents/mcp_config.json` no projeto. O campo é `serverUrl`; o Antigravity não aceita `httpUrl`.

```json
{
  "mcpServers": {
    "anka-ontologia-mercado": {
      "serverUrl": "https://ontologia.ankatech.com.br/mcp"
    }
  }
}
```

**Protocolo:** as páginas citadas não informam suporte à revisão 2026-07-28 (consulta em 27/11/2026).

**Documentação, conferida em 27/11/2026:** [MCP servers with Gemini CLI](https://geminicli.com/docs/tools/mcp-server/) e [MCP no Antigravity CLI](https://antigravity.google/docs/mcp?tab=cli).

## Servidor local

O mesmo servidor roda na sua máquina, em stdio, com o dado embutido no pacote. Você precisa do [uv](https://docs.astral.sh/uv/). Este servidor não usa a URL acima nem o transporte HTTP.

```bash
uvx anka-ontologia-mercado
```

**Claude Code, pelo plugin.** Dentro de uma sessão:

```text
/plugin marketplace add Anka-Tech/anka-ontologia-mercado
/plugin install anka-ontologia-mercado@anka-tech
```

O plugin só registra o comando `uvx anka-ontologia-mercado`. Sem plugin, o equivalente é `claude mcp add anka-ontologia-mercado -- uvx anka-ontologia-mercado`.

**Outros clientes.** Registre um servidor stdio com `command` `uvx` e `args` `["anka-ontologia-mercado"]`.

**Versão do dado.** A versão do pacote é a do dado: `2026.12.1` traz o dado de `2026-12-01`. O `uvx` reaproveita a versão em cache. Para atualizar, rode `uvx anka-ontologia-mercado@latest`.

**Aviso de versão nova.** Na primeira chamada de `get_dataset_info` de cada sessão, o servidor local consulta `pypi.org`, com limite de 2 segundos, e preenche `package_update` quando há versão mais nova. A consulta mostra o seu endereço IP ao PyPI e não envia nenhum dado seu além do que uma requisição HTTP carrega. Sem rede ou com qualquer falha, `package_update` vem vazio e o resto da resposta não muda. O servidor remoto não faz essa consulta.
