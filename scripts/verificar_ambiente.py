"""Verifica ferramentas e configuração local sem executar consultas BigQuery."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def command_version(command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise RuntimeError("Comando retornou erro")
    return result.stdout.strip().splitlines()[0]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exigir-autenticacao", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    checks = []

    def add(name, ok, evidence):
        checks.append({"nome": name, "status": "ok" if ok else "erro", "evidencia": evidence})

    add("python", (3, 11) <= sys.version_info[:2] < (3, 16), sys.version.split()[0])
    add("ambiente_isolado", sys.prefix != sys.base_prefix, sys.prefix != sys.base_prefix)

    try:
        from dotenv import load_dotenv
        from google.cloud import bigquery
        import google.auth

        load_dotenv(ROOT / ".env", override=False)
        add("google-cloud-bigquery", True, metadata.version("google-cloud-bigquery"))
        add("python-dotenv", True, metadata.version("python-dotenv"))
    except ImportError as error:
        add("dependencias", False, type(error).__name__)

    project = os.environ.get("GCP_PROJECT_ID", "")
    source_project = os.environ.get("SOURCE_PROJECT_ID", "")
    source_dataset = os.environ.get("SOURCE_DATASET_ID", "")
    add("configuracao", bool(project and source_project and source_dataset), {
        "projeto_execucao": project,
        "projeto_fonte": source_project,
        "dataset_fonte": source_dataset,
    })

    git = shutil.which("git")
    try:
        add("git", bool(git), command_version([git, "--version"]) if git else "ausente")
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        add("git", False, type(error).__name__)

    gcloud_entry = os.environ.get("FASE2_GCLOUD_ENTRYPOINT")
    gcloud = shutil.which("gcloud.cmd") or shutil.which("gcloud")
    try:
        command = [sys.executable, gcloud_entry, "version"] if gcloud_entry else [gcloud, "version"]
        add("gcloud", bool(gcloud_entry or gcloud), command_version(command) if gcloud_entry or gcloud else "ausente")
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        add("gcloud", False, type(error).__name__)

    requirements = ROOT / "requirements.txt"
    mismatch = []
    if requirements.exists():
        for line in requirements.read_text(encoding="utf-8-sig").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            name, expected = line.split("==", 1)
            try:
                if metadata.version(name) != expected:
                    mismatch.append(name)
            except metadata.PackageNotFoundError:
                mismatch.append(name)
    add("versoes_fixadas", requirements.exists() and not mismatch, mismatch)
    local_ready = all(check["status"] == "ok" for check in checks)

    adc_file = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not adc_file and os.environ.get("CLOUDSDK_CONFIG"):
        candidate = Path(os.environ["CLOUDSDK_CONFIG"]) / "application_default_credentials.json"
        adc_file = str(candidate) if candidate.exists() else None
    adc_present = bool(adc_file and Path(adc_file).is_file())
    adc_loadable = False
    if adc_present:
        try:
            import google.auth

            google.auth.load_credentials_from_file(adc_file)
            adc_loadable = True
        except Exception:
            adc_loadable = False
    if args.exigir_autenticacao:
        add("credenciais_adc", adc_loadable, "carregaveis" if adc_loadable else "login_pendente_ou_invalido")

    report = {
        "schema_version": 1,
        "verificado_em_utc": datetime.now(timezone.utc).isoformat(),
        "ambiente_local_pronto": local_ready,
        "autenticacao_gcp": "adc_carregavel_acesso_nao_testado" if adc_loadable else "pendente",
        "consultas_bigquery_executadas": 0,
        "checks": checks,
    }
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0 if local_ready and (not args.exigir_autenticacao or adc_loadable) else 1


if __name__ == "__main__":
    raise SystemExit(main())
