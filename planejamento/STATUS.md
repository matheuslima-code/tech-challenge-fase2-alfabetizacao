# Continuidade da execução

Atualizado em: **30/12/2026**. Fase atual: **T02 e T03 concluídas; próxima tarefa técnica: T04 — contratos, chaves e recortes**.

O [quadro atualizado](QUADRO_TAREFAS.md) apresenta todas as tarefas. Situação: **2 obrigatórias concluídas, 2 parciais e 30 a fazer**, além de T35–T36 de reserva/prazo. Não há tarefa em execução ativa ou bloqueio técnico aberto nesta revisão. O saldo conservador é **57 horas estimadas**, sem descontar as partes já adiantadas e sem registrar horas reais não medidas.

## Decisões confirmadas

- Projeto individual, disponibilidade de 3–4 horas por dia.
- Nuvem escolhida no plano: GCP, pela fonte no BigQuery e concentração dos componentes em um provedor.
- Fonte pública verificada: `basedosdados.br_inep_avaliacao_alfabetizacao`, localização `US`, sete tabelas acessíveis. Projeto próprio de execução: `tc-alfabetizacao-f2-3665b2`, API BigQuery habilitada e faturamento desvinculado. O projeto `feisty-reef-515514-g2` apenas veio no link e não é usado na execução.
- Esforço base: 60 horas; descanso em 31/12 e 01/01.
- Fechamento técnico em 14/01, envio previsto em 17/01 e prazo oficial em **19/01/2027 às 23:59**, informado por Matheus.
- Entrega centralizada em repositório **público no GitHub**, com README como índice e release pública final `v1.0.0` contendo os artefatos de entrega, incluindo vídeo e snapshot Gold. Links acessíveis sem login e testados em janela anônima. A pipeline será executada no GCP.
- Repositório criado: [matheuslima-code/tech-challenge-fase2-alfabetizacao](https://github.com/matheuslima-code/tech-challenge-fase2-alfabetizacao), branch principal `main`.
- Prioridade para todos os requisitos do PDF. Dashboard, modelo treinado, IaC e orquestração avançada não integram o caminho obrigatório.

## Preparação realizada

- [x] Ler o enunciado completo e conferir os critérios de avaliação.
- [x] Confirmar disponibilidade e preferência de nuvem com Matheus.
- [x] Preparar cronograma diário, tarefas com esforço/dependências e critérios de aceite.
- [x] Mapear exigências críticas, riscos e evidências de avaliação.
- [x] Criar diretório próprio da Fase 2, sem alterar o projeto da Fase 1.
- [x] Registrar o horário limite de 23:59 informado por Matheus.
- [x] Ajustar o planejamento à entrega integral pelo GitHub.
- [x] Definir acesso público por link para os avaliadores, sem login ou convite.
- [x] Registrar o link BigQuery fornecido por Matheus, distinguindo projeto da fonte e projeto selecionado no console.
- [x] Criar o repositório público na conta GitHub conectada `matheuslima-code`.
- [x] Preparar README, estrutura inicial, `.gitignore`, `.gitattributes` e `.env.example` sem credenciais.
- [x] Executar Python 3.13.7 existente no ambiente local e verificar autenticação do GitHub CLI.
- [x] Criar `.venv` isolada e instalar dependências Python com versões fixadas.
- [x] Preparar e verificar Git 2.56.1.windows.2 e Google Cloud CLI 596.0.2 portáteis.
- [x] Conectar a pasta local ao histórico da branch `main` e configurar acompanhamento de `origin/main`.
- [x] Preparar scripts de ativação, autenticação e verificação do ambiente e instruções de reprodução.
- [x] Verificar que `.env`, `.venv` e credenciais em `.local` estão ignorados pelo Git.
- [x] Validar ambiente local, `pip check` e reprovação do modo autenticado enquanto o login estiver pendente.
- [x] Matheus concluiu o login Google; verificador confirmou credenciais ADC carregáveis.
- [x] Confirmar projeto ativo via Cloud Resource Manager e tentar leitura de metadados BigQuery.
- [x] Persistir o erro de permissão do primeiro inventário sem incluir credenciais ou dados pessoais.
- [x] Confirmar com Matheus que o projeto anterior apenas veio no link.
- [x] Criar e configurar projeto próprio, sem vínculo de faturamento, com acesso à fonte verificado.
- [x] Concluir os metadados das sete tabelas e medir 427.814.743 bytes lógicos na fonte.
- [x] Executar seis perfis de contagem por ano, após dry run e com limite de 64 MiB por consulta.
- [x] Ler as 27 entradas do dicionário oficial e documentar cobertura temporal e diferenças entre tabelas.
- [x] Concluir T03 antecipadamente, com evidências e IDs dos jobs.

## Próxima ação técnica: T04

Previsão mantida: **02/01/2027 — 2 horas estimadas**. T01 administrativa ocupa mais uma hora nessa data; a antecipação de T03 preserva uma hora de folga técnica. Descanso de 31/12 e 01/01 e publicação de 17/01 permanecem no plano.

1. Abrir `docs/INVENTARIO_FONTE.md`, `evidencias/inventario_fonte.json` e `evidencias/perfil_fonte.json`.
2. Definir e verificar grãos e chaves de alunos, resultados e metas, preservando identificadores textuais.
3. Conferir os valores reais de rede/série e a interpretação de ano-base/ano-alvo; não assumir que todas as tabelas têm a mesma cobertura temporal.
4. Definir recorte de execução, relação município–UF e regras de comparação temporal, antes das transformações.
5. T01 administrativa permanece pendente: confirmar o fuso de 19/01 às 23:59 e eventual exigência institucional de registrar o link GitHub.

T03, prevista originalmente para 02/01, foi concluída em 30/12. O inventário tem `metadados_completos=true`, e o perfil tem `perfil_completo=true`. Os seis jobs de contagem processaram 49.104.560 bytes no total. Foram lidas 27 linhas de dicionário e exportados zero microdados individuais. O primeiro bloqueio de permissão foi resolvido com o projeto próprio; a evidência anterior permanece no histórico Git.

Achados para T04: alunos/municípios cobrem 2023–2025; resultados UF apenas 2025; metas municipais têm registros `ano` em 2023–2024 e colunas-alvo 2024–2030. Definir a semântica temporal antes do join. Redes `5` e `6` têm composições diferentes no dicionário.

Para retomar em conversa: **“Vamos executar a próxima tarefa da Fase 2 conforme o STATUS.md.”**

## Pendências antes de executar em nuvem

| Pendência | Resolver em | Observação |
|---|---|---|
| Fuso de referência e registro institucional do link | T01 | Prazo de 19/01 às 23:59 informado por Matheus; entrega GitHub definida, formalidade adicional a conferir |
| Contratos de dados, grãos, chaves e recortes | T04 | Metadados, anos e dicionário disponíveis; validar unicidade e relações antes das transformações |
| Limite monetário, billing e infraestrutura de execução | T05–T06 | Projeto próprio sem faturamento criado; orçamento e eventual vínculo de billing precedem serviços da pipeline completa |
| Canal de notificação de Matheus | T20 | Escolher e demonstrar recebimento da falha |

## Registro de sessões

| Data | Resultado | Evidência | Próxima ação |
|---|---|---|---|
| 30/12/2026 | Planejamento preparado | PLANO_EXECUCAO.md e TAREFAS.csv | T01 e T02 |
| 30/12/2026 | Horário limite registrado: 19/01/2027 às 23:59 | Informação de Matheus nesta conversa | Concluir os demais itens de T01 |
| 30/12/2026 | Entrega centralizada no GitHub, com release final | Decisão de Matheus nesta conversa | Definir e preparar repositório em T01–T02 |
| 30/12/2026 | Acesso público por link, sem login, definido para os avaliadores | Decisão de Matheus nesta conversa | Criar repositório público em T02 e testar links nas tarefas finais |
| 30/12/2026 | Link da tabela UF e projeto selecionado registrados | docs/FONTE_DADOS.md | Validar acesso e inventariar as tabelas em T03 |
| 30/12/2026 | Repositório público criado e estrutura inicial preparada | URL do repositório, README e arquivos de configuração | Concluir ambiente Python isolado, Git e CLI GCP em T02 |
| 30/12/2026 | T02 concluída: ambiente, Git local, ferramentas e dependências verificados | docs/AMBIENTE.md e evidencias/ambiente_local.json | Matheus conclui login Google para liberar T03 |
| 30/12/2026 | Login concluído, projeto ativo confirmado e inventário bloqueado por falta de permissão | evidencias/inventario_fonte.json e docs/AMBIENTE.md | Matheus confirma projeto próprio e resolve permissão de consumo/quota |
| 30/12/2026 | Matheus confirmou que o projeto anterior veio no link; criado projeto próprio sem faturamento | evidencias/projeto_gcp.json | Concluir inventário pela API BigQuery |
| 30/12/2026 | T03 concluída: sete esquemas, volumes, anos, dicionário e seis jobs de perfil | docs/INVENTARIO_FONTE.md e evidencias/perfil_fonte.json | T04: validar grãos, chaves e recortes |
| 30/12/2026 | Planejamento revisado com datas reais, evidências e tarefas parciais | QUADRO_TAREFAS.md e TAREFAS.csv | T04 e fechamento administrativo de T01 em 02/01 |

Foi criado o projeto cloud e habilitada a API BigQuery; foram executados apenas metadados e perfis de exploração. A pipeline batch/streaming e as camadas Bronze/Silver/Gold ainda não foram materializadas. T02 e T03 estão `Concluída`; T01 e T06 estão `Parcial`, com critérios remanescentes explícitos no CSV. T04 é a próxima tarefa técnica. A parte restante de T06 depende do orçamento e da arquitetura de T05. A release final continua planejada para 17/01.
