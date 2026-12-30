# Inventário da fonte — T03

Concluído em 30/12/2026, antecipando a atividade prevista para 02/01. Origem: `basedosdados.br_inep_avaliacao_alfabetizacao`, localização `US`. Projeto próprio de leitura: `tc-alfabetizacao-f2-3665b2`, com API BigQuery habilitada e faturamento desvinculado.

## Tabelas e cobertura observadas

| Tabela | Registros nos metadados | Bytes lógicos nos metadados | Anos observados |
|---|---:|---:|---|
| `alunos` | 6.090.791 | 423.435.976 | 2023, 2024, 2025 |
| `municipio` | 36.411 | 3.210.237 | 2023, 2024, 2025 |
| `uf` | 80 | 8.480 | 2025 |
| `meta_alfabetizacao_brasil` | 3 | 270 | 2023, 2024, 2025 |
| `meta_alfabetizacao_uf` | 81 | 7.374 | 2023, 2024, 2025 |
| `meta_alfabetizacao_municipio` | 10.704 | 1.151.232 | 2023, 2024 |
| `dicionario` | 27 | 1.174 | Campo próprio `cobertura_temporal`; não há coluna `ano` |

Total: **427.814.743 bytes lógicos** segundo os metadados. Esse total descreve o volume da fonte, não o consumo de uma consulta nem o armazenamento já materializado pelo projeto. As contagens são registros no grão da fonte, não quantidade de municípios ou alunos únicos validada.

Os esquemas completos, com tipos, descrições, atualização e informações de particionamento, estão em [inventario_fonte.json](../evidencias/inventario_fonte.json). Nenhuma das sete tabelas apresentou particionamento temporal ou por intervalo nos metadados consultados.

## Contagens por ano

| Tabela | 2023 | 2024 | 2025 |
|---|---:|---:|---:|
| `alunos` | 1.747.439 | 2.120.560 | 2.222.792 |
| `municipio` | 11.547 | 12.448 | 12.416 |
| `uf` | Ausente | Ausente | 80 |
| `meta_alfabetizacao_brasil` | 1 | 1 | 1 |
| `meta_alfabetizacao_uf` | 27 | 27 | 27 |
| `meta_alfabetizacao_municipio` | 5.352 | 5.352 | Ausente |

Ausente significa que a consulta não encontrou registros naquele ano; não representa valor zero do indicador. Nas tabelas de metas, o campo `ano` deve ser analisado em conjunto com as colunas `meta_alfabetizacao_2024` a `meta_alfabetizacao_2030`, distinguindo ano de referência/base e ano-alvo antes da integração.

## Estrutura e códigos que afetam T04

- `alunos`: `ano` inteiro; município, escola, aluno, caderno, série, rede, presença, preenchimento e alfabetização como strings; proficiência e peso como float. Preservar os identificadores em texto.
- `municipio` e `uf`: resultados por ano, território, série e rede, com taxas e proficiência. `municipio` não contém `sigla_uf`; a relação territorial ainda precisa ser definida e validada.
- Metas: apresentam `ano`, `rede`, taxa de referência, participação e colunas anuais de 2024 a 2030. Os recortes e a interpretação de `ano` precisam ser confirmados em T04.
- O dicionário oficial tem 27 entradas. Presença, preenchimento e alfabetização usam chaves `0` e `1`; série usa chave `2`. A descrição oficial da rede `5` é Pública (Estadual e Municipal), enquanto `6` é Pública (Federal, Estadual e Municipal). Não tratá-las como sinônimos sem verificar o recorte.
- As entradas do dicionário observadas têm `cobertura_temporal="(1)"`. Preservar esse valor de origem; ele não deve ser convertido em ano.

T03 não comprova unicidade de chaves, integridade de joins, cobertura categórica completa dos fatos ou consistência dos indicadores. Essas validações pertencem a T04 e às etapas de qualidade da pipeline.

## Execução e consumo medido

Foram executados seis agregados SQL de contagem por ano, após dry run, com teto de **67.108.864 bytes por consulta (64 MiB)**. Foram processados **49.104.560 bytes** ao todo. O dicionário foi lido pela API de dados da tabela, em 27 linhas. Nenhum microdado individual foi exportado.

Os IDs de jobs, SQL, estimativas, bytes processados, bytes faturáveis reportados e horários estão em [perfil_fonte.json](../evidencias/perfil_fonte.json). Bytes faturáveis são uma medida técnica do serviço e não representam uma fatura em moeda. O [estado do projeto](../evidencias/projeto_gcp.json) registra faturamento desativado; a estimativa da arquitetura completa permanece pendente para T05/T21–T22.

## Repetir a verificação

Com o ambiente ativado e um projeto próprio autorizado em `.env`:

```powershell
python scripts/inventariar_fonte.py
python scripts/perfilar_fonte.py --executar
```

Para apenas estimar o perfilamento, sem executar os agregados:

```powershell
python scripts/perfilar_fonte.py --output evidencias/perfil_estimativa.json
```

Próxima tarefa: T04, definir os grãos, as chaves, o recorte de rede/série e a comparação temporal de metas e resultados com base nesses dados reais.
