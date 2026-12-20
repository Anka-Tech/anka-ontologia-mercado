# Registro de mudanças

Uma entrada por release, a mais nova no topo. O mesmo texto vai ao GitHub Release da tag. Seção sem mudança não aparece.

## v2026.12.20 — 2026-12-20

### Versão e data

Versão: `v2026.12.20`

Data: 2026-12-20

### Dado

Total no dado: 952 conceitos, 2.580 relações, 18 mapeamentos, 54 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 2
- `concept_changed`: 8
- `relation_added`: 11

**Conceitos adicionados**

- `resolucao-bcb-547-2026` — Resolução BCB 547/2026
- `teste-de-intrusao` — Teste de intrusão

**Conceitos alterados**

- `banco-daycoval` — Banco Daycoval
- `kyriba` — Kyriba
- `limine-trust-dtvm` — Limine Trust DTVM
- `planner-corretora-de-valores` — Planner Corretora de Valores
- `resolucao-bcb-498-2025` — Resolução BCB 498/2025
- `resolucao-bcb-538-2025` — Resolução BCB 538/2025
- `resolucao-cmn-5-274-2025` — Resolução CMN 5.274/2025
- `vortx-dtvm` — Vórtx DTVM

### Ferramentas e contrato

- As ferramentas e os campos continuam os mesmos; nada quebra cliente.
- Corrige as normas de segurança cibernética apontadas na [issue 1](https://github.com/Anka-Tech/anka-ontologia-mercado/issues/1). A definição das resoluções CMN 5.274/2025 e BCB 538/2025 passa a cobrir os controles mínimos da política de segurança cibernética, o teste de intrusão anual e independente, a rastreabilidade com trilhas de auditoria, o desenvolvimento por terceiros, os requisitos de quem se comunica pela RSFN e o serviço de comunicação na RSFN como serviço relevante. A da BCB 498/2025 passa a citar a certificação de segurança da informação, a auditoria independente anual e os testes de intrusão do PSTI.
- Entra a Resolução BCB 547/2026, que altera a 498: a certificação deixa de admitir asseguração independente como alternativa, o Banco Central pode pedir relatório de asseguração razoável e a comprovação anual dos requisitos é revogada.
- Entra o conceito Teste de intrusão, com os rótulos pentest, teste de invasão e teste de penetração, exigido pelas resoluções CMN 4.893/2021, BCB 85/2021 e BCB 498/2025. A 498 passa a exigir também Certificação de sistema de gestão.
- Seguem ainda fontes novas para Banco Daycoval, Limine Trust DTVM, Planner e Vórtx DTVM, a definição completa da Kyriba e cinco relações `usa_sistema` dessas instituições.

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-12`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.20` estiver no PyPI.

## v2026.12.12 — 2026-12-12

### Versão e data

Versão: `v2026.12.12`

Data: 2026-12-12

### Dado

Total no dado: 950 conceitos, 2.569 relações, 18 mapeamentos, 54 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 39
- `concept_changed`: 33
- `relation_added`: 111
- `relation_changed`: 3
- `relation_removed`: 1

**Conceitos adicionados**

- `adyen` — Adyen
- `celcoin` — Celcoin
- `cielo` — Cielo
- `circular-bcb-3-970-2019` — Circular BCB 3.970/2019
- `credenciadoras-e-subcredenciadoras` — Credenciadoras e Subcredenciadoras
- `dock` — Dock
- `elo` — Elo
- `emissores-de-instrumentos-de-pagamento` — Emissores de instrumentos de pagamento
- `getnet` — Getnet
- `iniciadores-e-gateways-de-pagamento` — Iniciadores e gateways de pagamento
- `instituidores-de-arranjo-bandeiras` — Instituidores de arranjo (bandeiras)
- `mastercard` — Mastercard
- `matera` — Matera
- `mercado-pago` — Mercado Pago
- `pagbank` — PagBank
- `pismo` — Pismo
- `rede` — Rede
- `resolucao-bcb-142-2021` — Resolução BCB 142/2021
- `resolucao-bcb-256-2022` — Resolução BCB 256/2022
- `resolucao-bcb-343-2023` — Resolução BCB 343/2023
- `resolucao-bcb-515-2025` — Resolução BCB 515/2025
- `resolucao-bcb-524-2025` — Resolução BCB 524/2025
- `resolucao-bcb-530-2025` — Resolução BCB 530/2025
- `resolucao-bcb-541-2025` — Resolução BCB 541/2025
- `resolucao-bcb-554-2026` — Resolução BCB 554/2026
- `resolucao-bcb-565-2026` — Resolução BCB 565/2026
- `resolucao-bcb-566-2026` — Resolução BCB 566/2026
- `resolucao-bcb-584-2026` — Resolução BCB 584/2026
- `resolucao-bcb-595-2026` — Resolução BCB 595/2026
- `resolucao-bcb-596-2026` — Resolução BCB 596/2026
- `resolucao-bcb-597-2026` — Resolução BCB 597/2026
- `resolucao-bcb-603-2026` — Resolução BCB 603/2026
- `resolucao-bcb-610-2026` — Resolução BCB 610/2026
- `resolucao-bcb-617-2026` — Resolução BCB 617/2026
- `resolucao-cmn-4-753-2019` — Resolução CMN 4.753/2019
- `stone` — Stone
- `swap-swap-meios-de-pagamentos` — Swap (Swap Meios de Pagamentos)
- `visa` — Visa
- `zoop` — Zoop

**Conceitos alterados**

- `aai-assessor-de-investimentos` — AAI — Assessor de Investimentos
- `assertiva` — Assertiva
- `banco-banco-digital` — Banco / Banco Digital / IP
- `banco-comercial` — Banco Comercial
- `britech-corretora` — BRITech (corretora)
- `britech-fidc` — BRITech (FIDC)
- `britech-wealth` — BRITech (Wealth)
- `change` — Change
- `consultor-de-valores-mobiliarios` — Consultor de Valores Mobiliários
- `conta-de-pagamento` — Conta de Pagamento
- `credenciador` — Credenciador
- `datasite` — Datasite
- `domicilio-bancario` — Domicílio bancário
- `escritorio-vinculado-ao-btg-pactual` — Escritório vinculado ao BTG Pactual
- `gestora-de-fundos-alternativos` — Gestora de Fundos Alternativos
- `gorila-investimentos` — Gorila Investimentos
- `inoa` — Inoa
- `kyriba` — Kyriba
- `liquidacao-centralizada` — Liquidação centralizada
- `marketplace-na-cadeia-de-pagamento` — Marketplace na cadeia de pagamento
- `neurotech` — Neurotech
- `nuclea-cip` — Núclea (CIP)
- `qescritural-quicksoft` — Qescritural (QuickSoft)
- `resolucao-bcb-277-2022` — Resolução BCB 277/2022
- `s-p-capital-iq` — S&P Capital IQ
- `sap-treasury-and-risk-management` — SAP Treasury and Risk Management
- `sistema-cambio` — Sistema Câmbio
- `snc-resolve` — SNC Resolve
- `soter-senior-sistemas` — Soter (Sênior Sistemas)
- `split-payment` — Split payment
- `tryd-pro` — Tryd Pro
- `usuario-final-recebedor` — Usuário final recebedor
- `wba-software` — WBA Software

### Ferramentas e contrato

- As ferramentas e os campos continuam os mesmos; nada quebra cliente. Entra um predicado, `credenciado_por` (inversa `credencia`), na família Regulação: o item só exerce a atividade depois de credenciado pela entidade que o regulador autorizou a credenciar. A relação do assessor de investimentos com a ANCORD passa de `autorregulado_por` para ele.
- O segmento `banco-banco-digital` passa a se chamar Banco / Banco Digital / IP, com o mesmo id, e ganha quatro subcategorias de pagamentos: credenciadoras e subcredenciadoras, emissores de instrumentos de pagamento, instituidores de arranjo (bandeiras) e iniciadores e gateways de pagamento.
- Entram dez participantes de pagamentos (Cielo, Rede, Getnet, Stone, PagBank, Adyen, Mercado Pago, Visa, Mastercard e Elo) e seis plataformas de software (Dock, Pismo, Zoop, Matera, Celcoin e Swap). O papel de cada participante vem do texto da própria empresa ou da relação de arranjos do Banco Central; as fichas de software são `unverified`.
- Entram dezenove normas de pagamentos do Banco Central e do CMN: catorze de 2025 e 2026 e cinco normas-base anteriores. As resoluções BCB 565, 566 e 603 trazem `valid_from` em 2027-07-01 e as 584 e 610 em 2027-01-01: estão publicadas e ainda não produzem efeito. A 617 fica sem `valid_from`, porque o prazo dela conta de um ato futuro do Banco Central. A Resolução BCB 277/2022 passa a `amended`.
- Marketplace na cadeia de pagamento e Usuário final recebedor ganham definição de fonte oficial e passam a `verified`. Entram rótulos de mercado para a busca: Adquirência e Maquininha em Credenciador, SLC em Liquidação centralizada, Trava bancária em Domicílio bancário, Conta pré-paga em Conta de pagamento e Split em Split payment.
- Dezenove conceitos de sistemas e participantes que estavam sem definição voltam a ter uma.

### Esquema e regras

Regras: de 3 para 4. Frase de definição marcada como pesquisa da Anka sai sozinha do texto público; antes a definição inteira saía.

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-11`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.12` estiver no PyPI.

## v2026.12.11 — 2026-12-11

### Versão e data

Versão: `v2026.12.11`

Data: 2026-12-11

### Dado

Total no dado: 911 conceitos, 2.459 relações, 18 mapeamentos, 53 predicados, 8 esquemas.

Mudanças neste release:

- `concept_added`: 64
- `concept_changed`: 247
- `relation_added`: 215
- `relation_changed`: 210
- `relation_removed`: 18
- `mapping_changed`: 3

**Conceitos adicionados**

- `agenda-de-recebiveis` — Agenda de recebíveis
- `antecipacao-de-recebiveis` — Antecipação de recebíveis
- `arranjo-de-pagamento` — Arranjo de pagamento
- `boletador-validador-do-arquivo-de-posicao-5-0` — Boletador/Validador do Arquivo de Posição 5.0
- `certificado-de-deposito-de-acoes` — Certificado de Depósito de Ações
- `chargeback` — Chargeback
- `conta-bolsao` — Conta-bolsão
- `decreto-12-955-2026` — Decreto 12.955/2026
- `depositario-central` — Depositário Central
- `domicilio-bancario` — Domicílio bancário
- `emissor-de-instrumento-de-pagamento-pos-pago` — Emissor de instrumento de pagamento pós-pago
- `emissor-de-moeda-eletronica` — Emissor de moeda eletrônica
- `fundo-referenciado` — Fundo Referenciado
- `gateway-de-pagamento` — Gateway de pagamento
- `instituidor-de-arranjo-de-pagamento` — Instituidor de arranjo de pagamento
- `instrumento-de-pagamento` — Instrumento de pagamento
- `lei-12-865-2013` — Lei 12.865/2013
- `lei-complementar-214-2025` — Lei Complementar 214/2025
- `liquidacao-centralizada` — Liquidação centralizada
- `marketplace-na-cadeia-de-pagamento` — Marketplace na cadeia de pagamento
- `med-mecanismo-especial-de-devolucao` — MED (Mecanismo Especial de Devolução)
- `moeda-eletronica` — Moeda eletrônica
- `negociacao-de-alta-frequencia-hft` — Negociação de Alta Frequência (HFT)
- `pci-dss` — PCI DSS
- `pix-automatico` — Pix Automático
- `programa-de-integridade` — Programa de Integridade
- `psti-provedor-de-servicos-de-tecnologia-da-informacao` — PSTI (Provedor de Serviços de Tecnologia da Informação)
- `recolhimento-pelo-adquirente` — Recolhimento pelo adquirente
- `resolucao-bcb-103-2021` — Resolução BCB 103/2021
- `resolucao-bcb-246-2022` — Resolução BCB 246/2022
- `resolucao-bcb-304-2023` — Resolução BCB 304/2023
- `resolucao-bcb-402-2024` — Resolução BCB 402/2024
- `resolucao-bcb-494-2025` — Resolução BCB 494/2025
- `resolucao-bcb-495-2025` — Resolução BCB 495/2025
- `resolucao-bcb-496-2025` — Resolução BCB 496/2025
- `resolucao-bcb-497-2025` — Resolução BCB 497/2025
- `resolucao-bcb-498-2025` — Resolução BCB 498/2025
- `resolucao-bcb-501-2025` — Resolução BCB 501/2025
- `resolucao-bcb-506-2025` — Resolução BCB 506/2025
- `resolucao-bcb-514-2025` — Resolução BCB 514/2025
- `resolucao-bcb-517-2025` — Resolução BCB 517/2025
- `resolucao-bcb-518-2025` — Resolução BCB 518/2025
- `resolucao-bcb-522-2025` — Resolução BCB 522/2025
- `resolucao-bcb-559-2026` — Resolução BCB 559/2026
- `resolucao-bcb-561-2026` — Resolução BCB 561/2026
- `resolucao-bcb-562-2026` — Resolução BCB 562/2026
- `resolucao-bcb-569-2026` — Resolução BCB 569/2026
- `resolucao-bcb-587-2026` — Resolução BCB 587/2026
- `resolucao-bcb-590-2026` — Resolução BCB 590/2026
- `resolucao-bcb-613-2026` — Resolução BCB 613/2026
- `resolucao-bcb-80-2021` — Resolução BCB 80/2021
- `resolucao-bcb-81-2021` — Resolução BCB 81/2021
- `resolucao-bcb-96-2021` — Resolução BCB 96/2021
- `resolucao-cmn-5-261-2025` — Resolução CMN 5.261/2025
- `resolucao-cmn-5-320-2026` — Resolução CMN 5.320/2026
- `resolucao-conjunta-14-2025` — Resolução Conjunta 14/2025
- `resolucao-conjunta-21-2026` — Resolução Conjunta 21/2026
- `rsfn-rede-do-sistema-financeiro-nacional` — RSFN (Rede do Sistema Financeiro Nacional)
- `split-payment` — Split payment
- `subcredenciador` — Subcredenciador
- `tarifa-de-intercambio` — Tarifa de intercâmbio
- `taxa-de-desconto-mdr` — Taxa de desconto (MDR)
- `unidade-de-recebivel` — Unidade de recebível
- `usuario-final-recebedor` — Usuário final recebedor

**Conceitos alterados**

- `aai-assessor-de-investimentos` — AAI — Assessor de Investimentos
- `ability-wm-ability-invest` — Ability WM / Ability Invest
- `acoes-ordinarias-preferenciais-e-units` — Ações Ordinárias, Preferenciais e Units
- `addepar` — Addepar
- `administradora-de-fundos` — Administradora de Fundos
- `administradora-de-fundos-agente-fiduciario` — Administradora de Fundos / Agente Fiduciário
- `agente-fiduciario` — Agente Fiduciário
- `aging` — Aging
- `alm-asset-liability-management` — ALM — Asset Liability Management
- `anbima` — ANBIMA
- `api-da-administradora` — API da administradora
- `apis-do-open-finance` — APIs do Open Finance
- `arquivo-da-administradora` — Arquivo da administradora
- `arquivo-de-posicao-anbima-xml` — Arquivo de Posição ANBIMA (XML)
- `assertiva` — Assertiva
- `asset-management-de-banco` — Asset Management de Banco
- `banco` — Banco
- `banco-banco-digital` — Banco / Banco Digital
- `banco-daycoval` — Banco Daycoval
- `banco-de-cambio` — Banco de Câmbio
- `banco-digital` — Banco Digital
- `banco-sistemico` — Banco Sistêmico
- `beneficiario-de-previdencia` — Beneficiário de Previdência
- `bexs-plataforma-white-label-de-cambio` — Bexs (plataforma white-label de câmbio)
- `black101` — Black101
- `bloomberg-terminal` — Bloomberg Terminal
- `blue-chips` — Blue Chips
- `britech-atla-pas` — BRITech (Atla-PAS)
- `britech-corretora` — BRITech (corretora)
- `britech-fidc` — BRITech (FIDC)
- `britech-wealth` — BRITech (Wealth)
- `canal-de-dados-da-administradora` — Canal de dados da administradora
- `capital-protegido` — Capital Protegido
- `carta` — Carta
- `casa-de-cambio-capital-proprio` — Casa de Câmbio (capital próprio)
- `casa-de-cambio-corretora-de-cambio` — Casa de Câmbio / Corretora de Câmbio
- `cedro-technologies` — Cedro Technologies
- `cerc` — CERC
- `certificado-icp-brasil` — Certificado ICP-Brasil
- `change` — Change
- `circuit-breaker` — Circuit Breaker
- `circular-bcb-3-978-2020` — Circular BCB 3.978/2020
- `circular-susep-621-2021` — Circular SUSEP 621/2021
- `circular-susep-667-2022` — Circular SUSEP 667/2022
- `codigo-anbima-de-administracao-de-recursos-de-terceiros` — Código ANBIMA de Administração de Recursos de Terceiros
- `coe` — COE
- `come-cotas` — Come-Cotas
- `compensacao` — Compensação
- `conciliacao` — Conciliação
- `conglomerado-prudencial` — Conglomerado prudencial
- `consorcio` — Consórcio
- `consorcio-de-eletroeletronicos` — Consórcio de Eletroeletrônicos
- `consorcio-de-imoveis` — Consórcio de Imóveis
- `consorcio-de-servicos` — Consórcio de Serviços
- `consorcio-de-veiculos` — Consórcio de Veículos
- `consultoria-especializada` — Consultoria Especializada
- `consyst` — Consyst
- `conta-corrente` — Conta Corrente
- `corban` — Corban
- `corporate-venture-capital-cvc` — Corporate Venture Capital (CVC)
- `correspondente-cambial` — Correspondente Cambial
- `corretora-de-cambio` — Corretora de Câmbio
- `corretora-de-seguros` — Corretora de Seguros
- `corretora-de-valores-ctvm` — Corretora de Valores (CTVM)
- `corretora-dtvm` — Corretora / DTVM
- `corretora-internacional` — Corretora Internacional
- `credenciador` — Credenciador
- `credito-consignado` — Crédito Consignado
- `credito-especializado` — Crédito Especializado
- `criptografia-pos-quantica` — Criptografia pós-quântica
- `curva-de-juros` — Curva de Juros
- `cvm` — CVM
- `dashplan` — Dashplan
- `datasite` — Datasite
- `dcm-debt-capital-markets` — DCM — Debt Capital Markets
- `dealogic` — Dealogic
- `decisao-conjunta-bacen-cvm-17-2009` — Decisão Conjunta Bacen/CVM 17/2009
- `declaracao-no-irpf` — Declaração no IRPF
- `deflacao` — Deflação
- `deliberacao-anbima-no-73-2016-diretrizes-para-provisionamento-de-fidc` — Deliberação ANBIMA nº 73/2016 (Diretrizes para Provisionamento de FIDC)
- `dimensa-plataforma-de-fundos` — Dimensa (plataforma de fundos)
- `direito-creditorio` — Direito Creditório
- `distribuidor-de-cotas` — Distribuidor de cotas
- `distribuidora-dtvm` — Distribuidora (DTVM)
- `dolar-comercial` — Dólar Comercial
- `dolar-turismo` — Dólar Turismo
- `double-check` — Double Check
- `duck-creek-technologies` — Duck Creek Technologies
- `due-diligence` — Due Diligence
- `ecm-equity-capital-markets` — ECM — Equity Capital Markets
- `ecode-portal-de-custodia-do-daycoval` — ecode (portal de custódia do Daycoval)
- `efeito-vagao` — Efeito Vagão
- `emolumentos` — Emolumentos
- `enquadramento` — Enquadramento
- `entidade-de-investimento` — Entidade de investimento
- `entidade-fechada-de-previdencia-complementar` — Entidade Fechada de Previdência Complementar
- `entidade-registradora` — Entidade registradora
- `escritorio-vinculado-a-xp` — Escritório vinculado à XP
- `escritorio-vinculado-ao-btg-pactual` — Escritório vinculado ao BTG Pactual
- `escriturador-segmentos` — Escriturador
- `etf` — ETF
- `family-office-wealth-consultoria-cvm` — Family Office / Wealth / Consultoria CVM
- `fidc-instrumentos` — FIDC
- `fidc-segmentos` — FIDC
- `fintech-de-credito` — Fintech de Crédito
- `finvest-digital` — Finvest Digital
- `fromtis` — Fromtis
- `fundo-de-acoes` — Fundo de Ações
- `fundo-de-investimento` — Fundo de Investimento
- `fundo-di` — Fundo DI
- `fundos-de-previdencia` — Fundos de Previdência
- `gestao-de-cambio-e-hedge-corporativo` — Gestão de Câmbio e Hedge Corporativo
- `gestora` — Gestora
- `gestora-asset-management` — Gestora / Asset Management
- `gestora-de-fii` — Gestora de FII
- `gestora-de-fundos-alternativos` — Gestora de Fundos Alternativos
- `gestora-de-fundos-exclusivos-e-mandatos` — Gestora de Fundos Exclusivos e Mandatos
- `gestora-independente` — Gestora Independente
- `gorila-investimentos` — Gorila Investimentos
- `gorilla-ai` — Gorilla AI
- `grupo-economico` — Grupo econômico
- `grupo-economico-oliveira-trust` — Grupo econômico Oliveira Trust
- `guia-tecnico-anbima-de-melhores-praticas-para-metodologia-de-pdd-de-direitos-creditorios` — Guia Técnico ANBIMA de Melhores Práticas para Metodologia de PDD de Direitos Creditórios
- `guidewire` — Guidewire
- `igp-m` — IGP-M
- `incorporadora` — Incorporadora
- `informe-mensal-do-fidc` — Informe Mensal do FIDC
- `infraestrutura-do-mercado-financeiro` — Infraestrutura do Mercado Financeiro
- `inoa` — Inoa
- `inpc` — INPC
- `instituicao-de-pagamento` — Instituição de Pagamento
- `instrucao-normativa-iti-35-2026` — Instrução Normativa ITI 35/2026
- `insurtech` — InsurTech
- `intralinks` — Intralinks
- `investidor-anjo` — Investidor-Anjo
- `investment-banking` — Investment Banking
- `investtools-perform-it` — Investtools (Perform It)
- `iso-20022` — ISO 20022
- `jornada-de-uma-transacao` — Jornada de uma Transação
- `kanastra-administracao-de-recursos` — Kanastra Administração de Recursos
- `kanastra-plataforma-e-api` — Kanastra (plataforma e API)
- `kyriba` — Kyriba
- `lamina-do-fundo` — Lâmina do Fundo
- `limine-trust-dtvm` — Limine Trust DTVM
- `liquidacao` — Liquidação
- `liquidez-de-mercado` — Liquidez de Mercado
- `liquidez-do-fundo` — Liquidez do Fundo
- `m-a-advisory` — M&A Advisory
- `magnet-customer` — Magnet Customer
- `marcacao-a-mercado` — Marcação a Mercado
- `metatrader-5` — MetaTrader 5
- `mri-software` — MRI Software
- `multi-family-office` — Multi Family Office
- `nelogica-profitchart-profit-pro` — Nelogica ProfitChart / Profit Pro
- `neurotech` — Neurotech
- `notas-estruturadas` — Notas Estruturadas
- `nuclea-antiga-cip` — Núclea (antiga CIP)
- `nuclea-cip` — Núclea (CIP)
- `oliveira-trust-dtvm` — Oliveira Trust DTVM
- `open-finance` — Open Finance
- `operacao-de-exportacao` — Operação de Exportação
- `operacao-de-importacao` — Operação de Importação
- `pdd` — PDD
- `pgbl` — PGBL
- `planner-corretora-de-valores` — Planner Corretora de Valores
- `plano-de-continuidade-de-negocios` — Plano de Continuidade de Negócios
- `plataforma-de-controladoria-e-custodia-de-fundos` — Plataforma de controladoria e custódia de fundos
- `plataforma-de-intermediacao-imobiliaria` — Plataforma de Intermediação Imobiliária
- `plataforma-de-recebiveis-e-registradoras` — Plataforma de Recebíveis e Registradoras
- `plataforma-de-remessa-internacional` — Plataforma de Remessa Internacional
- `portal-da-administradora` — Portal da administradora
- `portal-de-dados-abertos-da-cvm` — Portal de Dados Abertos da CVM
- `portal-fidc-tech-intelligence` — Portal FIDC (Tech Intelligence)
- `prestadores-do-fidc` — Prestadores do FIDC
- `previdencia-complementar-aberta` — Previdência Complementar Aberta
- `previdencia-privada` — Previdência Privada
- `previdencia-social` — Previdência Social
- `private-banking` — Private Banking
- `private-capital` — Private Capital
- `private-equity-pe` — Private Equity (PE)
- `produtos-estruturados` — Produtos Estruturados
- `project-finance` — Project Finance
- `puma-trading-system-b3` — PUMA Trading System (B3)
- `qescritural-quicksoft` — Qescritural (QuickSoft)
- `qi-ctvm-antiga-singulare` — QI CTVM (antiga Singulare)
- `qi-tech-plataforma-e-api-de-fundos` — QI Tech (plataforma e API de fundos)
- `qore-dtvm` — QORE DTVM
- `quantum-axis` — Quantum Axis
- `real-estate` — Real Estate
- `recebiveis-de-arranjo-de-pagamento` — Recebíveis de arranjo de pagamento
- `reestruturacao-de-divida` — Reestruturação de Dívida
- `regras-e-procedimentos-anbima-de-agrt-anexo-complementar-v-fidc` — Regras e Procedimentos ANBIMA de AGRT — Anexo Complementar V (FIDC)
- `regulacao-financeira` — Regulação Financeira
- `resolucao-bcb-1-2020-regulamento-do-pix` — Resolução BCB 1/2020 (Regulamento do Pix)
- `resolucao-bcb-150-2021` — Resolução BCB 150/2021
- `resolucao-bcb-264-2022` — Resolução BCB 264/2022
- `resolucao-bcb-507-2025-manual-de-penalidades-do-pix` — Resolução BCB 507/2025 (Manual de Penalidades do Pix)
- `resolucao-bcb-538-2025` — Resolução BCB 538/2025
- `resolucao-bcb-85-2021` — Resolução BCB 85/2021
- `resolucao-cmn-4-734-2019` — Resolução CMN 4.734/2019
- `resolucao-cmn-4-893-2021` — Resolução CMN 4.893/2021
- `resolucao-cnsp-382-2020` — Resolução CNSP 382/2020
- `resolucao-cnsp-432-2021` — Resolução CNSP 432/2021
- `resolucao-conjunta-6-2023` — Resolução Conjunta 6/2023
- `resseguradora` — Resseguradora
- `resseguro` — Resseguro
- `s-p-capital-iq` — S&P Capital IQ
- `sap-treasury-and-risk-management` — SAP Treasury and Risk Management
- `securitizadora` — Securitizadora
- `securitizadora-imobiliaria-cri` — Securitizadora Imobiliária (CRI)
- `seguradora` — Seguradora
- `seguradora-corretora-de-seguros` — Seguradora / Corretora de Seguros
- `selic` — Selic
- `sienge-softplan` — Sienge (Softplan)
- `simcorp-dimension` — SimCorp Dimension
- `sinacor-b3` — SINACOR (B3)
- `single-family-office` — Single Family Office
- `sinqia-fundos` — Sinqia Fundos
- `sircon` — Sircon
- `snc-resolve` — SNC Resolve
- `soter-senior-sistemas` — Soter (Sênior Sistemas)
- `split-c` — Split-C
- `spread-bancario` — Spread Bancário
- `suitability` — Suitability
- `swap` — Swap
- `tabela-progressiva` — Tabela Progressiva
- `tabela-regressiva` — Tabela Regressiva
- `taxa-de-cambio` — Taxa de Câmbio
- `tesouraria-corporativa` — Tesouraria Corporativa
- `tesouraria-de-grandes-corporacoes` — Tesouraria de Grandes Corporações
- `tesouraria-de-medias-empresas` — Tesouraria de Médias Empresas
- `tesouro-direto` — Tesouro Direto
- `trading-algoritmico` — Trading Algorítmico
- `travelex-confidence` — Travelex Confidence
- `tributacao-da-previdencia` — Tributação da Previdência
- `tributacao-de-acoes` — Tributação de Ações
- `tributacao-de-fundos` — Tributação de Fundos
- `unisistemas` — UniSistemas
- `venture-capital-vc` — Venture Capital (VC)
- `vgbl` — VGBL
- `vortx-dtvm` — Vórtx DTVM
- `vortx-one` — Vórtx ONE
- `vrs-vortx` — VRS (Vórtx)
- `wba-software` — WBA Software
- `wealth-management` — Wealth Management
- `wnt-capital-dtvm` — WNT Capital DTVM
- `yardi-voyager` — Yardi Voyager

### Ferramentas e contrato

- As ferramentas, os campos e os predicados continuam os mesmos; nada quebra cliente.
- Entra o vocabulário de instituições de pagamento. Subcredenciador vira conceito próprio, com os rótulos Subadquirente, Subadquirência, Subcredenciadora e Facilitador de pagamentos, e o rótulo Subadquirente sai de Credenciador. Entram arranjo de pagamento, instituidor de arranjo (rótulo Bandeira), liquidação centralizada, emissores, moeda eletrônica, agenda, unidade de recebível, antecipação, domicílio bancário, conta-bolsão, chargeback, taxa de desconto (MDR), tarifa de intercâmbio, split payment, PSTI, RSFN, MED e Pix Automático.
- Entram a Lei 12.865/2013, a Lei Complementar 214/2025, o Decreto 12.955/2026, o PCI DSS e as normas do Banco Central e do CMN de 2025 e 2026 sobre autorização, capital mínimo, Pix, conta-bolsão e registro de recebíveis. Instituição de Pagamento e Recebíveis de arranjo de pagamento têm definição nova.
- Muitas fichas que já existiam ganham fonte oficial com data e passam a `verified`. Sete conceitos de sistemas e participantes ficam sem definição neste release, porque o texto que tinham não vinha de fonte oficial: `britech-corretora`, `britech-fidc`, `escritorio-vinculado-ao-btg-pactual`, `gestora-de-fundos-alternativos`, `qescritural-quicksoft`, `soter-senior-sistemas` e `wba-software`.

### Como atualizar

O servidor remoto responde com o dado novo depois da publicação, sem ação do cliente. Quem guarda respostas chama `list_changes` com `since=2026-12-04`. Quem usa o pacote local atualiza com `uvx anka-ontologia-mercado@latest` quando a versão `2026.12.11` estiver no PyPI.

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
