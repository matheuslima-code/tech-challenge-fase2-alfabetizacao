# Fonte de dados — BigQuery

Link fornecido por Matheus em 30/12/2026: [abrir tabela UF no console BigQuery](https://console.cloud.google.com/bigquery?p=basedosdados&d=br_inep_avaliacao_alfabetizacao&t=uf&page=table&project=feisty-reef-515514-g2&supportedpurview=project&ws=!1m0).

## Identificadores extraídos do link

| Elemento | Valor | Como foi identificado |
|---|---|---|
| Projeto da fonte | `basedosdados` | Parâmetro `p` |
| Dataset da fonte | `br_inep_avaliacao_alfabetizacao` | Parâmetro `d` |
| Tabela aberta | `uf` | Parâmetro `t` |
| Nome completo da tabela | `basedosdados.br_inep_avaliacao_alfabetizacao.uf` | Composição dos identificadores da fonte |
| Projeto selecionado no console | `feisty-reef-515514-g2` | Parâmetro `project` |

O projeto selecionado no console será a referência inicial para configurar a execução em T05–T06. O link, por si só, não comprova permissões, billing habilitado, localização dos recursos ou que a tabela da fonte tenha sido copiada para esse projeto.

## Situação da verificação

O acesso ao endereço do console pela ferramenta de navegação não foi possível. Depois da preparação do ambiente, Matheus concluiu o login Google, e a leitura de metadados foi tentada pela API BigQuery. A API recusou a chamada por falta de `serviceusage.services.use` no projeto consumidor `feisty-reef-515514-g2`. Os identificadores da fonte continuam baseados no link enviado por Matheus; esquemas, amostras e contagens ainda não foram obtidos, e nenhum job BigQuery foi executado.

T03 está bloqueada até confirmar o projeto de execução e resolver a permissão de consumo/quota. Em seguida, verificar permissões de leitura, localização do dataset, esquemas reais, anos disponíveis, cobertura e estimativas de volume antes das transformações. Ver o diagnóstico em [AMBIENTE.md](AMBIENTE.md).

## Inventário previsto em T03

O enunciado exige as seis entidades abaixo e o dicionário. Somente o endereço da tabela `uf` foi fornecido nesta conversa; os nomes das demais tabelas vêm do enunciado e ainda precisam ser conferidos no dataset.

| Tabela prevista | Referência |
|---|---|
| `uf` | Link enviado por Matheus e enunciado |
| `municipio` | Enunciado |
| `alunos` | Enunciado |
| `meta_alfabetizacao_brasil` | Enunciado |
| `meta_alfabetizacao_uf` | Enunciado |
| `meta_alfabetizacao_municipio` | Enunciado |
| `dicionario` | Enunciado |

O inventário deve registrar por tabela: identificador completo confirmado, localização, colunas/tipos, grão, chaves, códigos categóricos, anos, cobertura, atualização e volume estimado. A localização dos datasets de destino e os limites de consulta serão definidos a partir dessa verificação.
