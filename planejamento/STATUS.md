# Continuidade da execução

Atualizado em: **30/12/2026**. Fase atual: **T02 concluída e login realizado; T03 bloqueada por permissão no projeto GCP**.

## Decisões confirmadas

- Projeto individual, disponibilidade de 3–4 horas por dia.
- Nuvem escolhida no plano: GCP, pela fonte no BigQuery e concentração dos componentes em um provedor.
- Fonte indicada por Matheus: `basedosdados.br_inep_avaliacao_alfabetizacao.uf`. Projeto selecionado no console: `feisty-reef-515514-g2`, ativo e visível para a conta autenticada; primeiro acesso BigQuery recusado por falta de `serviceusage.services.use`. Billing, localização e esquemas ainda não verificados. Detalhes em `docs/FONTE_DADOS.md`.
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

## Próxima ação técnica: projeto/permissão → T03

1. Matheus confirma se `feisty-reef-515514-g2` é seu projeto ou apenas o projeto que veio no link da fonte. A pergunta está pendente nesta conversa.
2. Se for o projeto correto, um administrador concede `roles/serviceusage.serviceUsageConsumer` à conta do login; se for outro projeto, atualizar `.env` e o projeto de quota para um projeto próprio autorizado. Nenhum papel IAM foi alterado pelo assistente.
3. Repetir `python scripts/inventariar_fonte.py` e concluir T03; nenhuma transformação antes de conhecer os esquemas reais.
4. Conferir configurações de região/localização a partir do inventário e atualizar o status com as evidências.
5. T01 administrativa permanece pendente: confirmar o fuso de 19/01 às 23:59 e eventual exigência institucional de registrar o link GitHub.

T03, prevista originalmente para 02/01, foi iniciada com um script de metadados e está bloqueada. A tentativa gerou `evidencias/inventario_fonte.json` com `metadados_completos=false` e erro `Forbidden`. Nenhum esquema foi obtido, nenhum job SQL foi criado e nenhuma linha de dados foi lida. O login já está concluído; falta resolver o projeto consumidor/permissão.

Para retomar em conversa: **“Vamos executar a próxima tarefa da Fase 2 conforme o STATUS.md.”**

## Pendências antes de executar em nuvem

| Pendência | Resolver em | Observação |
|---|---|---|
| Fuso de referência e registro institucional do link | T01 | Prazo de 19/01 às 23:59 informado por Matheus; entrega GitHub definida, formalidade adicional a conferir |
| Projeto de execução e permissão de consumo/quota | Antes de concluir T03 | Login concluído; falta `serviceusage.services.use` em feisty-reef-515514-g2; confirmar projeto com Matheus |
| Cobertura, nomes de colunas e localização da fonte | T03–T04 | Link da tabela UF registrado; inventário real das sete tabelas ainda pendente |
| Limite monetário, billing e permissões de execução GCP | T05–T06 | Definir após confirmar projeto próprio e antes de provisionar ou executar carga |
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

Nenhum recurso cloud foi provisionado, nenhum dado da fonte foi carregado e a release final ainda não foi publicada. T02 está `Concluída`; T03 está `Bloqueada` por permissão/projeto de consumo, com login Google concluído. T01 conserva a pendência administrativa, e as demais tarefas permanecem `A fazer` até o respectivo critério ser verificado.
