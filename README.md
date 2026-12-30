# Tech Challenge — Fase 2: alfabetização no Brasil

Projeto individual de Matheus. Entrega oficial: **19/01/2027 às 23:59**, conforme informado por Matheus. Envio planejado: **17/01/2027**.

Repositório público: [matheuslima-code/tech-challenge-fase2-alfabetizacao](https://github.com/matheuslima-code/tech-challenge-fase2-alfabetizacao). Branch principal: `main`.

A entrega será centralizada em um repositório **público no GitHub**, com README como índice de código, documentação, evidências, dados de entrega e vídeo. A versão final será identificada por uma release pública `v1.0.0`, com links acessíveis aos avaliadores sem login. A publicação inicial contém o planejamento e a estrutura de desenvolvimento; a release de entrega será publicada após a implementação.

Projeto de uma pipeline híbrida batch/streaming para análise da alfabetização no Brasil, com camadas Bronze, Silver e Gold. A execução será feita no GCP. A pipeline, os recursos de nuvem e as evidências de execução ainda serão construídos.

Comece pelo [plano de execução](planejamento/PLANO_EXECUCAO.md). Acompanhe as atividades no [quadro de tarefas](planejamento/TAREFAS.csv) e registre a continuidade em [status](planejamento/STATUS.md).

A [referência da fonte no BigQuery](docs/FONTE_DADOS.md) registra a tabela `basedosdados.br_inep_avaliacao_alfabetizacao.uf` e o projeto selecionado no console, `feisty-reef-515514-g2`, informados pelo link de Matheus. A validação de acesso e dos esquemas será feita em T03.

O planejamento foi preparado a partir do enunciado da Fase 2 disponibilizado pelo curso. Os requisitos e os critérios de avaliação estão mapeados no plano de execução.

Premissas confirmadas em 30/12/2026: execução individual, disponibilidade de 3–4 horas por dia e escolha da nuvem pela simplicidade. O plano adota GCP e estima 60 horas de execução, além da preparação deste planejamento.

## Organização

| Caminho | Conteúdo |
|---|---|
| [planejamento/](planejamento/) | Cronograma, tarefas, status e decisões confirmadas |
| [docs/](docs/) | Fonte de dados e documentação técnica |
| [src/](src/) | Código da pipeline, a implementar |
| [sql/](sql/) | Consultas Bronze, Silver e Gold, a implementar |
| [tests/](tests/) | Testes essenciais, a implementar |
| [scripts/](scripts/) | Preparação e verificação do ambiente; execução/deploy da pipeline a implementar |
| [evidencias/](evidencias/) | Evidência do ambiente local e futuros registros de execução da pipeline |
| [data/](data/) | Orientação sobre armazenamento e artefatos de dados |

## Configuração inicial

O ambiente local foi preparado com Python isolado, Git, CLI Google Cloud e dependências fixadas em [requirements.txt](requirements.txt). As versões e os passos para outro clone estão em [docs/AMBIENTE.md](docs/AMBIENTE.md). O arquivo [.env.example](.env.example) documenta os identificadores conhecidos e as configurações pendentes.

No PowerShell, a partir da raiz do projeto:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
. .\scripts\ativar_ambiente.ps1
python scripts/verificar_ambiente.py
```

O login Google foi concluído, e as credenciais ADC foram carregadas. O primeiro acesso BigQuery foi bloqueado por falta de `serviceusage.services.use` no projeto de execução informado. Precisamos confirmar o projeto de trabalho e ajustar essa permissão antes de concluir o inventário; billing e localização dos dados continuam pendentes. A [evidência local](evidencias/ambiente_local.json) distingue ambiente preparado de acesso cloud autorizado.

O projeto já contém scripts de ativação, autenticação e verificação do ambiente. Os comandos da pipeline serão documentados à medida que forem implementados e verificados; a pipeline ainda não está implementada.

## Entrega final planejada

O README final reunirá arquitetura implementada, reprodução, resultados, regras de qualidade, observabilidade, custos medidos, limitações e aplicação futura em IA. Vídeo executivo de até cinco minutos e snapshot oficial da Gold serão anexados à release final. Todos os links de entrega serão testados sem login.
