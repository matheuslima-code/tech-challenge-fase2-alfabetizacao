# Ambiente de desenvolvimento

Preparação local concluída em 30/12/2026. A evidência está em [ambiente_local.json](../evidencias/ambiente_local.json). A verificação confirma ferramentas, ambiente Python isolado, dependências, identificadores de configuração e credenciais ADC carregáveis; não executa consultas nem comprova acesso ao BigQuery.

## Versões verificadas

| Componente | Versão |
|---|---|
| Python | 3.13.7 |
| Git for Windows / MinGit | 2.56.1.windows.2 |
| Google Cloud CLI | 596.0.2 |
| google-cloud-bigquery | 3.47.2 |
| python-dotenv | 1.2.5 |

[requirements.in](../requirements.in) declara as dependências diretas. [requirements.txt](../requirements.txt) fixa todas as dependências Python instaladas e verificadas. `pip check` não encontrou incompatibilidades.

## Usar neste computador

Abra o PowerShell na pasta da Fase 2. O ambiente `.venv` e as ferramentas portáteis já foram preparados. A execução de scripts está restrita por padrão neste Windows; o primeiro comando abaixo permite scripts locais somente no processo atual, sem mudar a política permanente.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
. .\scripts\ativar_ambiente.ps1
python scripts/verificar_ambiente.py
git status
```

O ativador usa `.venv` e, quando presentes, Git/Cloud CLI em `work/fase2-tools` na pasta superior do repositório. Esses binários não são versionados. O PATH e as variáveis mudam apenas na sessão aberta. Uma autorização Git limitada à pasta deste projeto e à sessão resolve a diferença de proprietário entre o sandbox e o usuário Windows; não é criada exceção global.

A distribuição portátil do Cloud SDK é executada pelo seu entrypoint Python oficial, por meio da função `gcloud` criada pelo ativador. Por isso `gcloud version` funciona nesta sessão mesmo sem um instalador global ou wrapper `.cmd`.

## Reproduzir a partir de outro clone no Windows

Instale Python 3.13, Git e a CLI do Google Cloud pelas fontes oficiais. Com um Python convencional, que inclui `venv`, execute na raiz do clone:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
. .\scripts\ativar_ambiente.ps1
python -m pip check
python scripts/verificar_ambiente.py
```

Se `.env` já existir, preserve seus valores em vez de sobrescrevê-lo. Antes de verificar ou autenticar, preencha `GCP_PROJECT_ID` com um projeto próprio. No ambiente de Matheus foi configurado `tc-alfabetizacao-f2-3665b2`. A fonte pertence a `basedosdados` e está em `US`, valor já preenchido no exemplo. Região de compute, buckets e datasets de saída continuam pendentes até o provisionamento.

Neste computador foi usado `virtualenv` para criar `.venv` a partir de um runtime Python embutido já existente. A reprodução em outro clone não depende do diretório da Fase 1: use a instalação convencional de Python descrita acima.

## Autorizar a conta Google

O login no console web não autentica automaticamente o código local. Para autorizar a CLI e o cliente Python, Matheus deve executar o script e concluir o consentimento na página do Google:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\scripts\autenticar_gcp.ps1
```

O script seleciona o projeto de `.env`, executa `gcloud auth login --update-adc` e configura o projeto de quota das Application Default Credentials (ADC). A configuração da CLI e o arquivo ADC ficam em `.local/gcloud`, que está ignorado pelo Git. Senhas, tokens e arquivos de credenciais não devem ser copiados para a conversa ou para os arquivos publicados.

Depois do login, na mesma janela ou após reativar o ambiente:

```powershell
. .\scripts\ativar_ambiente.ps1
python scripts/verificar_ambiente.py --exigir-autenticacao
```

Esse modo exige um arquivo ADC carregável e retorna erro se ele estiver ausente ou inválido. O verificador local não comprova acesso à fonte nem billing habilitado. Neste ambiente, T03 já comprovou o acesso por metadados e consultas de perfil; T05–T06 validarão os requisitos da pipeline completa. Nenhum recurso é provisionado pelos scripts de preparação.

## Resolução do primeiro acesso e projeto próprio

Matheus concluiu o login em 30/12/2026. O projeto `feisty-reef-515514-g2` está ativo e pode ser visualizado pela conta autenticada. Porém, a primeira leitura de metadados BigQuery retornou `Forbidden`: falta `serviceusage.services.use` para utilizar esse projeto como consumidor/quota. A consulta à política IAM também foi recusada; nenhuma permissão foi modificada.

Matheus confirmou que o projeto apenas veio no link. Foi criado o projeto dedicado `tc-alfabetizacao-f2-3665b2`, sem conta de faturamento vinculada, e habilitada a API BigQuery. O projeto da CLI, o projeto de quota das ADC e o `.env` passaram a apontar para esse projeto próprio. A conta tem papel de proprietário no projeto criado; nenhum acesso do projeto antigo foi alterado. Após a propagação das permissões, a leitura da fonte foi bem-sucedida.

Para repetir no ambiente de Matheus:

```powershell
. .\scripts\ativar_ambiente.ps1
gcloud auth application-default set-quota-project tc-alfabetizacao-f2-3665b2
python scripts/inventariar_fonte.py
python scripts/perfilar_fonte.py --executar
```

O inventário usa apenas as APIs de metadados; não cria jobs SQL nem lê linhas de microdados. Ele persiste o resultado, inclusive falhas de acesso, e retorna erro quando o inventário estiver incompleto.

O perfilamento é separado: seis agregações SQL de contagem por ano, cada uma com dry run e limite de 64 MiB, mais a leitura das 27 entradas do dicionário oficial. Os jobs processaram 49.104.560 bytes ao todo, sem exportação de microdados individuais. Os campos de bytes faturáveis reportados pelo BigQuery são unidades de consumo, não comprovantes de cobrança monetária. O projeto continua com `billingEnabled=false`.

Para estimar sem executar consultas, use `python scripts/perfilar_fonte.py --output evidencias/perfil_estimativa.json`. O modo sem `--executar` faz apenas dry run e grava um arquivo separado da evidência executada.

O sandbox atende a esta exploração inicial. A pipeline completa requer avaliar as limitações do sandbox e o faturamento necessário para Cloud Run/Pub/Sub e outros serviços; essa decisão será tomada com orçamento definido em T05, antes da infraestrutura de T06.

## Referências

- [Instalação oficial do Git para Windows](https://git-scm.com/install/windows).
- [Instalação da CLI do Google Cloud](https://docs.cloud.google.com/sdk/docs/downloads-interactive).
- [Cliente Python do BigQuery](https://docs.cloud.google.com/python/docs/reference/bigquery/latest).
- [Autorização gcloud e opção update-adc](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login).
- [ADC para desenvolvimento local](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment).
- [Diagnóstico de ADC e permissão Service Usage Consumer](https://docs.cloud.google.com/docs/authentication/troubleshoot-adc).
- [BigQuery sandbox e limitações](https://docs.cloud.google.com/bigquery/docs/sandbox).

Referências consultadas em 30/12/2026.
