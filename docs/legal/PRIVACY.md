versão: 1.3 · vigência: a partir de 2026-12-02

# Política de Privacidade da Anka Ontologia de Mercado

A Anka Ontologia de Mercado é uma ferramenta pública e gratuita: um servidor MCP que responde sobre conceitos do mercado financeiro brasileiro. Não há cadastro nem login. Esta política diz o que o servidor grava, para quê e por quanto tempo.

## 1. Quem é o controlador

ANKA TECH SERVICOS EM INTELIGENCIA LTDA, CNPJ 51.180.911/0001-89 ("Anka").

A Anka é agente de tratamento de pequeno porte (Resolução CD/ANPD nº 2/2022) e, por isso, não indica encarregado. Para falar com a Anka sobre seus dados, use o contato privacidade@ankatech.com.br.

## 2. O que gravamos

| O quê | Campos | Por quanto tempo |
| --- | --- | --- |
| Feedback enviado pela ferramenta `send_feedback` | texto do feedback (até 2.000 caracteres), ferramenta e consulta citadas (opcionais), origem declarada (usuário ou modelo), data e hora (UTC), versão do servidor e do dado | 90 dias |
| Termo buscado que a base não tem | termo buscado (até 200 caracteres), ferramenta, data e hora (UTC), versão do servidor e do dado | 90 dias |
| Registro de acesso | data e hora (UTC), endereço IP e porta de origem, método e caminho do pedido, código de resposta | 6 meses, salvo pedido de preservação ou ordem judicial (seção 5); apagado sozinho em até 15 dias depois |
| Inventário de acessos ao registro de acesso | identidade e endereço IP da equipe da Anka que acessa o registro, data e hora, arquivo lido; é dado da equipe da Anka, não de quem usa a ferramenta | 400 dias |
| Contagem de uso | ferramenta chamada, resultado (achado, não achado, ambíguo, erro), faixa de tempo de resposta, tipo de aplicativo cliente (de uma lista fechada, como Claude Code ou Cursor), versão do servidor e do dado, hora (UTC) | 90 dias no registro do servidor |

Quando a função de resumo diário de uso for ativada, um resumo numérico por hora, sem dado pessoal, será copiado para o registro interno de métricas da Anka e não terá prazo de apagamento.

O feedback, o termo não achado e a contagem de uso não levam IP, identificador de cliente nem cabeçalho do pedido. Antes de gravar, o servidor troca por uma marca o que parece e-mail, CPF ou telefone no feedback e no termo buscado. O registro de acesso não leva o conteúdo do pedido, a consulta feita nem o navegador. No mesmo log do feedback ficam também, pelos mesmos 90 dias, a contagem de uso e linhas técnicas do serviço: a contagem de registros descartados pelo limite de volume e avisos de erro da plataforma, sem dado de quem fez o pedido.

O servidor não usa cookies, rastreadores nem ferramentas de análise de terceiros. Ele só conta as chamadas, sem saber quem as fez.

**Não envie dado pessoal** no feedback nem nas consultas. A ferramenta não precisa dele. Se você enviar, o servidor mascara e-mail, CPF e telefone; o resto é gravado como qualquer outro texto.

## 3. Para quê, e com que base

| Finalidade | Dado | Base legal (LGPD) |
| --- | --- | --- |
| Corrigir respostas e completar a base | feedback e termo não achado | legítimo interesse (art. 7º, IX), com avaliação escrita que você pode pedir pelo contato da seção 5 |
| Guardar o registro de acesso exigido do provedor de aplicação (Marco Civil da Internet, Lei 12.965/2014, art. 15) | registro de acesso | cumprimento de obrigação legal (art. 7º, II) |
| Limitar o número de pedidos por endereço IP e investigar abuso | endereço IP no limite de pedidos (avaliado no momento do pedido, sem gravar por essa proteção) e no registro de acesso, quando a investigação o consulta | legítimo interesse (art. 7º, IX), com avaliação escrita que você pode pedir pelo contato da seção 5 |
| Guardar o inventário de quem acessou o registro de acesso, para auditoria e segurança | identidade e IP da equipe da Anka que acessa o registro, com data, hora e arquivo lido; guardado por 400 dias | legítimo interesse (art. 7º, IX), com avaliação escrita que você pode pedir pelo contato da seção 5 |
| Medir o uso do serviço | contagem de uso | não é dado pessoal: não identifica quem pediu |

O registro de acesso só é entregue a terceiros por ordem judicial.

Para propor correções à base, a equipe da Anka lê todo dia um resumo do feedback e dos termos não achados. Uma rotina automática gera o resumo e o guarda num repositório privado da Anka no GitHub. A parte do resumo que pode conter o texto enviado é apagada pela própria rotina quando o resumo completa 90 dias; depois disso ficam só a data e as contagens. Se a equipe exportar o feedback à mão, a cópia e as propostas que saem dela são apagadas em até 90 dias depois da exportação. Essas cópias não identificam quem enviou, porque o registro não tem esse dado.

## 4. Onde os dados ficam

Os registros ficam na Amazon Web Services (AWS), na região us-east-1, nos Estados Unidos. O registro de acesso fica num armazenamento separado e privado, na mesma região, numa conta da AWS da Anka. Os resumos da seção 3 ficam no GitHub, num repositório privado da Anka. O GitHub guarda e processa dados nos Estados Unidos e em outros países onde ele opera. AWS e GitHub tratam os dados como operadoras da Anka. Isso é uma transferência internacional de dados.

## 5. Seus direitos

Você pode pedir confirmação de que tratamos dado seu, acesso, correção, eliminação, informação sobre com quem compartilhamos, e se opor a um tratamento (LGPD, art. 18). Como os registros não têm identificador de pessoa, para achar um registro precisamos da data e da hora aproximadas e do texto enviado, ou do endereço IP e do horário do acesso.

O registro de acesso é exceção: ele é guardado por 6 meses por obrigação legal (Marco Civil, art. 15; LGPD, art. 16, I), não é eliminado a pedido antes do prazo e é apagado sozinho logo depois. Como o endereço IP não prova quem é a pessoa, a quem pede informamos só se existe registro para o IP e o horário indicados, e quantos; o conteúdo só sai por ordem judicial.

Se uma autoridade pedir, ou um juiz ordenar, que guardemos um registro de acesso além dos 6 meses, mantemos uma cópia desse registro pelo prazo do pedido ou da ordem, e a apagamos quando ele acaba.

- Pedido com dado pessoal: escreva para privacidade@ankatech.com.br. Respondemos em até 15 dias.
- Dúvida ou problema que não envolva dado pessoal: abra uma issue no repositório público do projeto.

Você também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).

## 6. Segurança

A conexão com o servidor é só por HTTPS, com TLS 1.2 ou mais recente. O servidor só responde a pedidos que passam pela nossa rede de entrega, que limita os pedidos por endereço IP e não grava amostra deles. A função que atende o pedido recebe os cabeçalhos e repassa ao servidor só os de uma lista permitida; o log dela não grava o endereço IP nem os cabeçalhos. O registro de acesso guarda só data, hora, IP, porta, método, caminho e código de resposta, num armazenamento privado, cifrado com chave própria da Anka, e não é publicado. Só a equipe da Anka o acessa, com login individual e autenticação em dois fatores, e cada acesso ao armazenamento do registro de acesso fica registrado: quem, quando e qual arquivo.

Se houver incidente de segurança que possa causar risco ou dano relevante, comunicamos à ANPD e publicamos um aviso no repositório público em até 3 dias úteis depois de sabermos que ele afetou dado pessoal. Como não temos cadastro, o aviso público é o meio de falar com quem foi afetado.

## 7. Crianças e adolescentes

A ferramenta não se destina a menores de 18 anos. Se soubermos que um registro é de menor de 18 anos, apagamos o feedback e o termo buscado desse registro no mesmo dia útil.

## 8. Mudanças nesta política

Esta política tem versão e data no topo. Cada mudança sai numa versão nova, publicada no repositório público, onde o histórico das versões anteriores fica disponível. Mudança de finalidade, de prazo ou de com quem compartilhamos é anunciada no topo desta página e na nota do release em que entra.
