### ADF pipeline template

- Import `pipeline_etl.json` into ADF Studio (Author > Pipelines > Import).
- Replace `AzureFunction_linkedService` with your real linked service that hosts a function or web activity which triggers your Python ETL (for demo, you can point to any HTTP endpoint you control).
- Parameters:
  - `input_path`: source CSV/Parquet path or URL
  - `table_name`: destination table name

Alternative: Replace the Azure Function activity with a Copy Activity + Databricks/Notebook for transform, if that better matches your stack.


