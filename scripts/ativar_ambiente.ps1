# Executar com dot sourcing: . .\scripts\ativar_ambiente.ps1
if ($MyInvocation.InvocationName -ne '.') {
    throw 'Execute com dot sourcing: . .\scripts\ativar_ambiente.ps1'
}

$fase2Root = Split-Path -Parent $PSScriptRoot
$fase2Workspace = Split-Path -Parent $fase2Root
$fase2Portable = Join-Path $fase2Workspace 'work/fase2-tools'
$fase2Python = Join-Path $fase2Root '.venv/Scripts/python.exe'

if (-not (Test-Path -LiteralPath $fase2Python)) {
    throw 'Ambiente .venv ausente. Siga docs/AMBIENTE.md antes de ativar.'
}

$fase2Candidates = @(
    (Join-Path $fase2Root '.venv/Scripts'),
    (Join-Path $fase2Portable 'git/cmd'),
    (Join-Path $fase2Portable 'gcloud/google-cloud-sdk/bin')
)
foreach ($fase2Dir in $fase2Candidates) {
    if ((Test-Path -LiteralPath $fase2Dir) -and ($env:PATH -split ';') -notcontains $fase2Dir) {
        $env:PATH = "$fase2Dir;$env:PATH"
    }
}

$env:VIRTUAL_ENV = Join-Path $fase2Root '.venv'
$env:PYTHONUTF8 = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PIP_DISABLE_PIP_VERSION_CHECK = '1'
# Autoriza apenas esta pasta em processos Git da sessao, sem alterar configuracao global.
if ($env:FASE2_GIT_SAFE_DIRECTORY -ne $fase2Root) {
    $fase2GitConfigCount = 0
    if ($env:GIT_CONFIG_COUNT -match '^\d+$') { $fase2GitConfigCount = [int]$env:GIT_CONFIG_COUNT }
    [Environment]::SetEnvironmentVariable("GIT_CONFIG_KEY_$fase2GitConfigCount", 'safe.directory', 'Process')
    [Environment]::SetEnvironmentVariable("GIT_CONFIG_VALUE_$fase2GitConfigCount", $fase2Root, 'Process')
    $env:GIT_CONFIG_COUNT = [string]($fase2GitConfigCount + 1)
    $env:FASE2_GIT_SAFE_DIRECTORY = $fase2Root
}
$env:CLOUDSDK_PYTHON = $fase2Python
$env:CLOUDSDK_CONFIG = Join-Path $fase2Root '.local/gcloud'
$env:CLOUDSDK_CORE_DISABLE_USAGE_REPORTING = 'true'
$env:CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK = 'true'

$fase2GcloudEntry = Join-Path $fase2Portable 'gcloud/google-cloud-sdk/lib/gcloud.py'
if (Test-Path -LiteralPath $fase2GcloudEntry) {
    $env:FASE2_GCLOUD_ENTRYPOINT = $fase2GcloudEntry
    function global:gcloud {
        & $env:CLOUDSDK_PYTHON $env:FASE2_GCLOUD_ENTRYPOINT @args
    }
}

$fase2Adc = Join-Path $env:CLOUDSDK_CONFIG 'application_default_credentials.json'
if ((Test-Path -LiteralPath $fase2Adc) -and -not $env:GOOGLE_APPLICATION_CREDENTIALS) {
    $env:GOOGLE_APPLICATION_CREDENTIALS = $fase2Adc
}

Write-Host 'Ambiente da Fase 2 ativado nesta sessao do PowerShell.'
