"""Perfila anos da fonte com dry run e limite por consulta; não lê microdados individuais."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from pathlib import Path
import json
import os

from dotenv import load_dotenv
from google.api_core.exceptions import GoogleAPICallError
from google.cloud import bigquery


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LIMIT = 64 * 1024 * 1024


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--executar", action="store_true", help="Executa agregados após o dry run; sem a flag apenas estima.")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_LIMIT)
    parser.add_argument("--output", type=Path, default=ROOT / "evidencias/perfil_fonte.json")
    args = parser.parse_args()
    if args.max_bytes <= 0:
        parser.error("--max-bytes deve ser positivo")
    load_dotenv(ROOT / ".env", override=False)
    inventory = json.loads((ROOT / "evidencias/inventario_fonte.json").read_text(encoding="utf-8"))
    if not inventory["metadados_completos"]:
        raise SystemExit("Execute inventariar_fonte.py com acesso válido antes do perfilamento.")
    client = bigquery.Client(project=os.environ["GCP_PROJECT_ID"])
    location = inventory["localizacao_dataset"]
    profiles = []
    errors = []
    dictionary = []

    for table in inventory["tabelas"]:
        table_id = table["tabela"]
        if table_id.endswith(".dicionario"):
            if args.executar:
                try:
                    if table["linhas_metadados"] > 1000:
                        raise ValueError("Dicionário excede o limite de leitura desta etapa")
                    dictionary = [dict(row) for row in client.list_rows(table_id, max_results=1000, timeout=30)]
                except (GoogleAPICallError, ValueError) as error:
                    errors.append({"tabela": table_id, "tipo_erro": type(error).__name__})
            continue

        sql = f"SELECT ano, COUNT(*) AS quantidade_registros FROM `{table_id}` GROUP BY ano ORDER BY ano"
        profile = {"tabela": table_id, "sql": sql, "max_bytes": args.max_bytes}
        profiles.append(profile)
        try:
            dry = client.query(sql, location=location,
                job_config=bigquery.QueryJobConfig(dry_run=True, use_query_cache=False), timeout=30)
            profile["bytes_estimados_dry_run"] = dry.total_bytes_processed
            if dry.total_bytes_processed is None or dry.total_bytes_processed > args.max_bytes:
                errors.append({"tabela": table_id, "tipo_erro": "LimiteBytesDryRun"})
                continue
            if args.executar:
                config = bigquery.QueryJobConfig(
                    maximum_bytes_billed=args.max_bytes,
                    labels={"projeto": "tech_challenge", "etapa": "inventario"},
                )
                job = client.query(sql, location=location, job_config=config, timeout=30)
                profile["anos_e_contagens"] = [dict(row) for row in job.result(timeout=60)]
                profile.update({
                    "job_id": job.job_id,
                    "bytes_processados": job.total_bytes_processed,
                    "bytes_faturaveis_reportados": job.total_bytes_billed,
                    "cache_hit": job.cache_hit,
                    "inicio_utc": job.started.isoformat() if job.started else None,
                    "fim_utc": job.ended.isoformat() if job.ended else None,
                })
        except GoogleAPICallError as error:
            errors.append({"tabela": table_id, "tipo_erro": type(error).__name__})

    complete = args.executar and not errors and bool(dictionary) and all("anos_e_contagens" in p for p in profiles)
    report = {
        "schema_version": 1,
        "perfilado_em_utc": datetime.now(timezone.utc).isoformat(),
        "projeto_cliente": client.project,
        "localizacao": location,
        "modo": "executado" if args.executar else "dry_run",
        "max_bytes_por_consulta": args.max_bytes,
        "perfil_completo": complete,
        "consultas_sql_executadas": sum("job_id" in p for p in profiles),
        "bytes_processados_total": sum(p.get("bytes_processados") or 0 for p in profiles),
        "microdados_individuais_exportados": 0,
        "perfis": profiles,
        "dicionario": dictionary,
        "erros": errors,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "modo": report["modo"], "perfil_completo": complete,
        "anos": {p["tabela"].rsplit(".", 1)[1]: p.get("anos_e_contagens") for p in profiles},
        "bytes_processados_total": report["bytes_processados_total"],
        "entradas_dicionario": len(dictionary), "erros": errors,
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
