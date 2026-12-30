# Tech Challenge — Fase 2: alfabetização no Brasil

Projeto individual de Matheus. Entrega oficial: **19/01/2027 às 23:59**, conforme informado por Matheus. Envio planejado: **17/01/2027**.

Repositório público: [matheuslima-code/tech-challenge-fase2-alfabetizacao](https://github.com/matheuslima-code/tech-challenge-fase2-alfabetizacao). Branch principal: `main`.

A entrega será centralizada em um repositório **público no GitHub**, com README como índice de código, documentação, evidências, dados de entrega e vídeo. A versão final será identificada por uma release pública `v1.0.0`, com links acessíveis aos avaliadores sem login. A publicação inicial contém o planejamento e a estrutura de desenvolvimento; a release de entrega será publicada após a implementação.

Projeto de uma pipeline híbrida batch/streaming para análise da alfabetização no Brasil, com camadas Bronze, Silver e Gold. O ambiente, o projeto GCP e o inventário da fonte estão prontos. A pipeline, o armazenamento das camadas e o processamento em Cloud Run serão construídos nas próximas tarefas.

Comece pelo [quadro atualizado de tarefas](planejamento/QUADRO_TAREFAS.md): duas tarefas concluídas, duas parciais e T04 como próxima atividade técnica. O [plano de execução](planejamento/PLANO_EXECUCAO.md) detalha o escopo, o [CSV](planejamento/TAREFAS.csv) contém datas previstas/reais e evidências, e o [status](planejamento/STATUS.md) indica de onde retomar.

A fonte pública é `basedosdados.br_inep_avaliacao_alfabetizacao`. O projeto próprio de execução é `tc-alfabetizacao-f2-3665b2`, criado sem vínculo de faturamento e com a API BigQuery habilitada. O projeto que veio no link original não é usado na execução. O [inventário concluído](docs/INVENTARIO_FONTE.md) registra as sete tabelas, esquemas, anos, dicionário e volumes medidos.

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

O login Google foi concluído, e o acesso à fonte está funcionando pelo projeto próprio. O dataset está na localização `US`. As seis consultas de perfil passaram pelo dry run e pelo limite de 64 MiB por consulta; os resultados e os IDs dos jobs estão em [perfil_fonte.json](evidencias/perfil_fonte.json). A infraestrutura da pipeline e o orçamento de execução serão definidos nas próximas tarefas.

O projeto já contém scripts de ativação, autenticação e verificação do ambiente. Os comandos da pipeline serão documentados à medida que forem implementados e verificados; a pipeline ainda não está implementada.

## Entrega final planejada

O README final reunirá arquitetura implementada, reprodução, resultados, regras de qualidade, observabilidade, custos medidos, limitações e aplicação futura em IA. Vídeo executivo de até cinco minutos e snapshot oficial da Gold serão anexados à release final. Todos os links de entrega serão testados sem login.
