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

Se `.env` já existir, preserve seus valores em vez de sobrescrevê-lo. O projeto de execução inicial é `feisty-reef-515514-g2`; a fonte pertence a `basedosdados`. Confira as configurações antes de usar outro projeto. Região, localização do BigQuery, buckets e datasets de saída continuam pendentes até o inventário e o provisionamento.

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

Esse modo exige um arquivo ADC carregável e retorna erro se ele estiver ausente ou inválido. Isso ainda não prova acesso à fonte nem billing habilitado; T03 validará a leitura de metadados, e T05–T06 validarão os requisitos de execução cloud. Nenhum recurso é provisionado pelos scripts de preparação.

## Situação do primeiro acesso

Matheus concluiu o login em 30/12/2026. O projeto `feisty-reef-515514-g2` está ativo e pode ser visualizado pela conta autenticada. Porém, a primeira leitura de metadados BigQuery retornou `Forbidden`: falta `serviceusage.services.use` para utilizar esse projeto como consumidor/quota. A consulta à política IAM também foi recusada; nenhuma permissão foi modificada.

Confirmar se esse é o projeto que Matheus controla. Se for o projeto correto, um administrador precisa conceder `roles/serviceusage.serviceUsageConsumer` à conta autenticada, ou uma permissão equivalente já prevista pela política da organização. Se o projeto apenas veio no link da fonte, configurar em `.env` um projeto próprio com as permissões necessárias. Isso não altera o projeto público de origem `basedosdados`.

Depois do ajuste e da propagação, atualizar o projeto de quota e repetir o inventário:

```powershell
. .\scripts\ativar_ambiente.ps1
# Substitua abaixo se o projeto de execucao for outro.
gcloud auth application-default set-quota-project feisty-reef-515514-g2
python scripts/inventariar_fonte.py
```

O inventário usa apenas as APIs de metadados; não cria jobs SQL nem lê linhas de microdados. Ele persiste o resultado, inclusive falhas de acesso, e retorna erro quando o inventário estiver incompleto.

## Referências

- [Instalação oficial do Git para Windows](https://git-scm.com/install/windows).
- [Instalação da CLI do Google Cloud](https://docs.cloud.google.com/sdk/docs/downloads-interactive).
- [Cliente Python do BigQuery](https://docs.cloud.google.com/python/docs/reference/bigquery/latest).
- [Autorização gcloud e opção update-adc](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login).
- [ADC para desenvolvimento local](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment).
- [Diagnóstico de ADC e permissão Service Usage Consumer](https://docs.cloud.google.com/docs/authentication/troubleshoot-adc).

Referências consultadas em 30/12/2026.
