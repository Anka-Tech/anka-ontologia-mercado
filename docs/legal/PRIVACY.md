versão: 1.0 · vigência: a partir da publicação do primeiro release

# Política de Privacidade da Anka Ontologia de Mercado

A Anka Ontologia de Mercado é uma ferramenta pública e gratuita: um servidor MCP que responde sobre conceitos do mercado financeiro brasileiro. Não há cadastro nem login. Esta política diz o que o servidor grava, para quê e por quanto tempo.

## 1. Quem é o controlador

ANKA TECH SERVICOS EM INTELIGENCIA LTDA, CNPJ 51.180.911/0001-89 ("Anka").

Encarregado pelo tratamento de dados pessoais: a própria Anka, pelo contato privacidade@ankatech.com.br.

## 2. O que gravamos

| O quê | Campos | Por quanto tempo |
| --- | --- | --- |
| Feedback enviado pela ferramenta `send_feedback` | texto do feedback (até 2.000 caracteres), ferramenta e consulta citadas (opcionais), origem declarada (usuário ou modelo), data e hora (UTC), versão do servidor e do dado | 90 dias |
| Termo buscado que a base não tem | termo buscado (até 200 caracteres), ferramenta, data e hora (UTC), versão do servidor e do dado | 90 dias |
| Registro de acesso | data e hora (UTC), endereço IP e porta de origem, método e caminho do pedido, código de resposta | no mínimo 6 meses, apagado depois de cerca de 12 meses |

O feedback e o termo não achado não levam IP, identificador de cliente nem cabeçalho do pedido. O registro de acesso não leva o conteúdo do pedido, a consulta feita nem o navegador. No mesmo log do feedback ficam também, pelos mesmos 90 dias, linhas técnicas do serviço: a contagem de registros descartados pelo limite de volume e avisos de erro da plataforma, sem dado de quem fez o pedido.

O servidor não usa cookies, rastreadores nem ferramentas de análise.

**Não envie dado pessoal** no feedback nem nas consultas. A ferramenta não precisa dele. Se você enviar, ele é gravado como qualquer outro texto.

## 3. Para quê, e com que base

| Finalidade | Dado | Base legal (LGPD) |
| --- | --- | --- |
| Corrigir respostas e completar a base | feedback e termo não achado | legítimo interesse (art. 7º, IX) |
| Guardar o registro de acesso exigido do provedor de aplicação (Marco Civil da Internet, Lei 12.965/2014, art. 15) | registro de acesso | cumprimento de obrigação legal (art. 7º, II) |
| Limitar o número de pedidos por endereço IP, contra abuso | endereço IP, avaliado no momento do pedido e não gravado por essa proteção | legítimo interesse (art. 7º, IX) |

O registro de acesso só é entregue a terceiros por ordem judicial.

Para propor correções à base, a equipe da Anka exporta o feedback e o termo não achado para uma análise interna. A cópia exportada e as propostas que saem dela podem conter o texto enviado e não têm, hoje, prazo de eliminação. Elas ficam em ferramentas internas da Anka, entre elas o gestor de tarefas Linear, nos Estados Unidos, e não identificam quem enviou, porque o registro não tem esse dado.

## 4. Onde os dados ficam

Os registros ficam na Amazon Web Services (AWS), na região us-east-1, nos Estados Unidos. As cópias de análise da seção 3 ficam também no Linear, nos Estados Unidos. AWS e Linear tratam os dados como operadoras da Anka. Isso é uma transferência internacional de dados (LGPD, art. 33).

## 5. Seus direitos

Você pode pedir confirmação de que tratamos dado seu, acesso, correção, eliminação, informação sobre com quem compartilhamos, e se opor a um tratamento (LGPD, art. 18). Como os registros não têm identificador de pessoa, para achar um registro precisamos da data e da hora aproximadas e do texto enviado, ou do endereço IP e do horário do acesso.

O registro de acesso é exceção: ele é guardado por obrigação legal (Marco Civil, art. 15; LGPD, art. 16, I) e não é eliminado a pedido antes do prazo. Como o endereço IP não prova quem é a pessoa, a quem pede informamos só se existe registro para o IP e o horário indicados, e quantos; o conteúdo só sai por ordem judicial.

- Pedido com dado pessoal: escreva para privacidade@ankatech.com.br. Respondemos em até 15 dias.
- Dúvida ou problema que não envolva dado pessoal: abra uma issue no repositório público do projeto.

Você também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).

## 6. Segurança

A conexão com o servidor é só por HTTPS. Os registros ficam numa conta da AWS da Anka e não são publicados.

Se houver incidente de segurança que possa causar risco ou dano relevante, comunicamos à ANPD nos prazos da lei e publicamos um aviso no repositório público.

## 7. Crianças e adolescentes

A ferramenta não se destina a menores de 18 anos.

## 8. Mudanças nesta política

Esta política tem versão e data no topo. Cada mudança sai numa versão nova, publicada no repositório público, onde o histórico das versões anteriores fica disponível.
