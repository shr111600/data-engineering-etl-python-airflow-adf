import argparse
import json

from src.etl.pipeline import run_pipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Run ETL locally")
    parser.add_argument("--input", dest="input_path", help="Input file path or URL", required=False)
    parser.add_argument("--table", dest="table_name", help="Destination table name", default="taxi_trips")
    args = parser.parse_args()

    result = run_pipeline(input_path=args.input_path, output_table=args.table_name)
    print(json.dumps(result.__dict__, indent=2, default=str))


if __name__ == "__main__":
    main()


