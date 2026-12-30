"""Lê metadados da fonte via BigQuery API, sem criar jobs SQL ou ler microdados."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from pathlib import Path
import json
import os

from dotenv import load_dotenv
from google.api_core.exceptions import GoogleAPICallError
from google.cloud import bigquery


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_TABLES = (
    "alunos",
    "municipio",
    "uf",
    "meta_alfabetizacao_brasil",
    "meta_alfabetizacao_uf",
    "meta_alfabetizacao_municipio",
    "dicionario",
)


def iso(value):
    return value.isoformat() if value else None


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "evidencias/inventario_fonte.json")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env", override=False)
    project = os.environ.get("GCP_PROJECT_ID")
    source_project = os.environ.get("SOURCE_PROJECT_ID")
    source_dataset = os.environ.get("SOURCE_DATASET_ID")
    if not all((project, source_project, source_dataset)):
        raise SystemExit("Confira GCP_PROJECT_ID, SOURCE_PROJECT_ID e SOURCE_DATASET_ID em .env.")

    client = bigquery.Client(project=project)
    dataset_id = f"{source_project}.{source_dataset}"
    dataset = None
    listed = []
    tables = []
    errors = []

    def record_error(target, error):
        entry = {"recurso": target, "tipo_erro": type(error).__name__}
        if "serviceusage.services.use" in str(error):
            entry["permissao_requerida"] = "serviceusage.services.use"
            entry["papel_recomendado_pela_api"] = "roles/serviceusage.serviceUsageConsumer"
        errors.append(entry)

    try:
        dataset = client.get_dataset(dataset_id, timeout=30)
        listed = sorted(table.table_id for table in client.list_tables(dataset_id, timeout=30))
    except GoogleAPICallError as error:
        record_error(dataset_id, error)

    for name in EXPECTED_TABLES if dataset is not None and not errors else ():
        table_id = f"{dataset_id}.{name}"
        try:
            table = client.get_table(table_id, timeout=30)
        except GoogleAPICallError as error:
            record_error(table_id, error)
            continue
        tables.append({
            "tabela": table_id,
            "tipo": table.table_type,
            "localizacao": table.location,
            "linhas_metadados": table.num_rows,
            "bytes_logicos_metadados": table.num_bytes,
            "criada_em": iso(table.created),
            "modificada_em": iso(table.modified),
            "particionamento_temporal": table.time_partitioning.to_api_repr() if table.time_partitioning else None,
            "particionamento_intervalo": table.range_partitioning.to_api_repr() if table.range_partitioning else None,
            "clustering": table.clustering_fields,
            "schema": [field.to_api_repr() for field in table.schema],
        })

    report = {
        "schema_version": 1,
        "inventariado_em_utc": datetime.now(timezone.utc).isoformat(),
        "projeto_cliente": project,
        "dataset_fonte": dataset_id,
        "localizacao_dataset": dataset.location if dataset else None,
        "tabelas_listadas": listed,
        "tabelas_esperadas": list(EXPECTED_TABLES),
        "metadados_completos": len(tables) == len(EXPECTED_TABLES) and not errors,
        "consultas_sql_executadas": 0,
        "linhas_de_dados_lidas": 0,
        "anos_cobertura_chaves_codigos": "pendente_de_perfilamento",
        "tabelas": tables,
        "erros": errors,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "dataset": dataset_id,
        "localizacao": dataset.location if dataset else None,
        "tabelas_com_metadados_lidos": len(tables),
        "linhas_metadados": {t["tabela"].rsplit(".", 1)[1]: t["linhas_metadados"] for t in tables},
        "bytes_logicos_metadados": sum(t["bytes_logicos_metadados"] or 0 for t in tables) if tables else None,
        "erros": errors,
        "consultas_sql_executadas": 0,
    }, ensure_ascii=False, indent=2))
    return 0 if report["metadados_completos"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
