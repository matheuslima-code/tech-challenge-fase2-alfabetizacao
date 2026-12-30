# Continuidade da execução

Atualizado em: **30/12/2026**. Fase atual: **repositório público criado e estrutura inicial preparada; pipeline ainda não implementada**.

## Decisões confirmadas

- Projeto individual, disponibilidade de 3–4 horas por dia.
- Nuvem escolhida no plano: GCP, pela fonte no BigQuery e concentração dos componentes em um provedor.
- Fonte indicada por Matheus: `basedosdados.br_inep_avaliacao_alfabetizacao.uf`. Projeto selecionado no console: `feisty-reef-515514-g2`; acesso, billing, localização e esquemas ainda não verificados. Detalhes em `docs/FONTE_DADOS.md`.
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

## Próxima sessão: T01 → T02

1. Horário limite registrado: 19/01 às 23:59. Conferir o fuso de referência e eventual exigência institucional de registrar o link GitHub.
2. Repositório público criado e estrutura inicial preparada. Concluir a configuração do ambiente local para T02.
3. Preparar ambiente Python isolado para a Fase 2 e verificar Git e CLI GCP. Um runtime Python 3.13.7 funcional foi encontrado; o comando `python` do PATH permanece indisponível.
4. Conferir `.env.example` durante o inventário e o provisionamento, preservando credenciais fora do repositório.
5. Atualizar o CSV e este arquivo com evidência e próxima ação.

T03, prevista para 02/01: começar pela referência `basedosdados.br_inep_avaliacao_alfabetizacao.uf` registrada em `docs/FONTE_DADOS.md` e inspecionar as seis entidades e o dicionário, conferindo esquema, anos, localização, volume, chaves e cobertura antes de escrever as transformações. A tentativa de abrir o console pela ferramenta de navegação não permitiu acesso; nenhum inventário ou job foi executado.

Para retomar em conversa: **“Vamos executar a próxima tarefa da Fase 2 conforme o STATUS.md.”**

## Pendências antes de executar em nuvem

| Pendência | Resolver em | Observação |
|---|---|---|
| Fuso de referência e registro institucional do link | T01 | Prazo de 19/01 às 23:59 informado por Matheus; entrega GitHub definida, formalidade adicional a conferir |
| Ambiente Python isolado, Git e CLI GCP | T02 | Runtime Python 3.13.7 e GitHub CLI funcionais encontrados; Git e CLI GCP ainda pendentes |
| Cobertura, nomes de colunas e localização da fonte | T03–T04 | Link da tabela UF registrado; inventário real das sete tabelas ainda pendente |
| Limite monetário, conta/billing e permissões GCP | T05–T06 | Projeto selecionado no link: feisty-reef-515514-g2; confirmar permissões e billing antes de provisionar ou executar carga |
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

Nenhum recurso cloud foi provisionado, nenhum dado da fonte foi carregado e a release final ainda não foi publicada. T02 está `Em andamento`: a criação do repositório foi concluída, mas a preparação completa do ambiente permanece pendente. As demais tarefas de execução permanecem `A fazer` até o respectivo critério ser verificado.
