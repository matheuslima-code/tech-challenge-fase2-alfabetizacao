# Fonte de dados — BigQuery

Link fornecido por Matheus em 30/12/2026: [abrir tabela UF no console BigQuery](https://console.cloud.google.com/bigquery?p=basedosdados&d=br_inep_avaliacao_alfabetizacao&t=uf&page=table&project=feisty-reef-515514-g2&supportedpurview=project&ws=!1m0).

## Identificadores extraídos do link

| Elemento | Valor | Como foi identificado |
|---|---|---|
| Projeto da fonte | `basedosdados` | Parâmetro `p` |
| Dataset da fonte | `br_inep_avaliacao_alfabetizacao` | Parâmetro `d` |
| Tabela aberta | `uf` | Parâmetro `t` |
| Nome completo da tabela | `basedosdados.br_inep_avaliacao_alfabetizacao.uf` | Composição dos identificadores da fonte |
| Projeto que veio no link | `feisty-reef-515514-g2` | Parâmetro `project`; não é usado para a execução |

Matheus confirmou que o projeto do parâmetro `project` apenas veio no link. Esse parâmetro não identifica o proprietário da fonte. O projeto público de origem é `basedosdados`; para a execução foi criado `tc-alfabetizacao-f2-3665b2`, sem vínculo de faturamento.

## Situação da verificação

Em 30/12/2026, depois do login Google e da configuração do projeto próprio, as sete tabelas foram verificadas pela API BigQuery. O dataset está em `US`, com 427.814.743 bytes lógicos informados pelos metadados. As consultas de contagem por ano e a leitura do dicionário também foram concluídas.

T03 foi concluída antecipadamente. O [inventário documentado](INVENTARIO_FONTE.md), os [metadados completos](../evidencias/inventario_fonte.json) e o [perfil com jobs e dicionário](../evidencias/perfil_fonte.json) registram a verificação. Grãos, chaves e regras de comparação serão fechados em T04.

## Tabelas verificadas em T03

As seis entidades e o dicionário exigidos pelo enunciado foram encontrados no dataset público.

| Tabela verificada | Referência inicial |
|---|---|
| `uf` | Link enviado por Matheus e enunciado |
| `municipio` | Enunciado |
| `alunos` | Enunciado |
| `meta_alfabetizacao_brasil` | Enunciado |
| `meta_alfabetizacao_uf` | Enunciado |
| `meta_alfabetizacao_municipio` | Enunciado |
| `dicionario` | Enunciado |

O inventário registra identificadores, localização, colunas/tipos, atualização, linhas e volume. O perfil confirma anos e categorias do dicionário. Os grãos e as chaves ainda serão validados em T04, sem assumir unicidade apenas pelo nome das colunas.

Abrir a fonte com o projeto próprio selecionado: [tabela UF no BigQuery](https://console.cloud.google.com/bigquery?p=basedosdados&d=br_inep_avaliacao_alfabetizacao&t=uf&page=table&project=tc-alfabetizacao-f2-3665b2).
