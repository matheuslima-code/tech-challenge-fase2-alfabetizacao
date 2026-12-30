# Armazenamento dos dados

Os dados da fonte serão acessados no BigQuery conforme [documentação da fonte](../docs/FONTE_DADOS.md). Bronze, Silver e Gold serão materializadas no GCP durante a implementação.

Esta pasta não deve receber microdados ou credenciais no histórico Git. A base Gold oficial para a Fase 3 será preservada no GCP e disponibilizada como snapshot versionado na release final, com esquema, contagem de linhas e checksum.

Nenhum dado foi carregado ou exportado nesta publicação inicial.
