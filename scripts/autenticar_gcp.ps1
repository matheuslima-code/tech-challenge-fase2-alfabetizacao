$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'ativar_ambiente.ps1')

if (-not (Get-Command gcloud -ErrorAction SilentlyContinue)) {
    throw 'Google Cloud CLI ausente. Siga docs/AMBIENTE.md.'
}

$fase2EnvPath = Join-Path (Split-Path -Parent $PSScriptRoot) '.env'
if (-not (Test-Path -LiteralPath $fase2EnvPath)) {
    throw 'Copie .env.example para .env e confira GCP_PROJECT_ID antes de autenticar.'
}

$fase2ProjectMatch = [regex]::Match([IO.File]::ReadAllText($fase2EnvPath), '(?m)^GCP_PROJECT_ID=([a-z][a-z0-9-]{4,28}[a-z0-9])\s*$')
$fase2Project = $fase2ProjectMatch.Groups[1].Value
if (-not $fase2Project) {
    throw 'GCP_PROJECT_ID ausente ou invalido em .env. Use o formato GCP_PROJECT_ID=seu-projeto.'
}

& gcloud config set project $fase2Project --quiet
if ($LASTEXITCODE -ne 0) { throw 'Falha ao configurar o projeto do GCP.' }

Write-Host 'Conclua o login na janela do Google que sera aberta.'
& gcloud auth login --update-adc
if ($LASTEXITCODE -ne 0) { throw 'Autenticacao nao concluida.' }

$fase2Adc = Join-Path $env:CLOUDSDK_CONFIG 'application_default_credentials.json'
if (Test-Path -LiteralPath $fase2Adc) {
    $env:GOOGLE_APPLICATION_CREDENTIALS = $fase2Adc
}

& gcloud auth application-default set-quota-project $fase2Project
if ($LASTEXITCODE -ne 0) {
    throw 'Login realizado, mas falta permissao para usar o projeto de quota. Confira IAM e a API do projeto.'
}

Write-Host 'Login concluido. Execute python scripts/verificar_ambiente.py --exigir-autenticacao.'
