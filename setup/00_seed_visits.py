# Databricks notebook source
# MAGIC %md
# MAGIC # Seed the application `visits` table (synthetic)
# MAGIC Simulates the table that the visits API writes to. Run once before the ETL.
# MAGIC Visits from 2026-11-24 onward that came through the UI have no insurance plan code.

# COMMAND ----------

dbutils.widgets.text("catalog", "demo_catalog")
dbutils.widgets.text("schema", "clinic_demo")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
fq = f"`{catalog}`.`{schema}`"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {fq}")

# COMMAND ----------

from pyspark.sql import functions as F

# Column mapping lets the demo rename a column later (schema drift scenario).
spark.sql(f"""
CREATE OR REPLACE TABLE {fq}.visits (
  visit_id STRING,
  patient_id STRING,
  visit_type STRING,
  insurance_plan_code STRING,
  source_channel STRING,
  visit_date DATE
)
COMMENT 'Synthetic copy of the clinic application visits table'
TBLPROPERTIES (
  'delta.columnMapping.mode' = 'name',
  'delta.minReaderVersion' = '2',
  'delta.minWriterVersion' = '5'
)
""")

visit_types = ["Annual Exam", "Follow-up", "Procedure", "Consult"]
plans = ["BCBS-PPO", "AETNA-HMO", "CIGNA-PPO", "MEDICARE-B", "UHC-CHOICE", "SELF-PAY"]

days = spark.sql("SELECT explode(sequence(DATE'2026-10-12', DATE'2026-12-01', INTERVAL 1 DAY)) AS visit_date")

visits = (
    days.crossJoin(spark.range(0, 25).withColumnRenamed("id", "n"))
    .withColumn(
        "visit_id",
        F.concat(F.lit("V"), F.date_format("visit_date", "yyMMdd"), F.lpad(F.col("n").cast("string"), 3, "0")),
    )
    .withColumn("patient_id", F.concat(F.lit("P"), F.lpad((F.abs(F.hash("visit_id")) % 400).cast("string"), 4, "0")))
    .withColumn("visit_type", F.element_at(F.array(*[F.lit(v) for v in visit_types]), (F.abs(F.hash("visit_id", F.lit("t"))) % len(visit_types)) + 1))
    .withColumn("source_channel", F.when(F.abs(F.hash("visit_id", F.lit("c"))) % 10 == 0, "import").otherwise("ui"))
    .withColumn("_plan", F.element_at(F.array(*[F.lit(p) for p in plans]), (F.abs(F.hash("visit_id", F.lit("p"))) % len(plans)) + 1))
    .withColumn(
        "insurance_plan_code",
        F.when((F.col("visit_date") >= F.lit("2026-11-24").cast("date")) & (F.col("source_channel") == "ui"), F.lit(None).cast("string"))
        .otherwise(F.col("_plan")),
    )
    .select("visit_id", "patient_id", "visit_type", "insurance_plan_code", "source_channel", "visit_date")
)

visits.write.mode("append").insertInto(f"{catalog}.{schema}.visits")

# COMMAND ----------

display(spark.sql(f"""
SELECT date_trunc('week', visit_date) AS week_start,
       count(*) AS visits,
       sum(CASE WHEN insurance_plan_code IS NULL THEN 1 ELSE 0 END) AS null_plan_code
FROM {fq}.visits GROUP BY 1 ORDER BY 1
"""))
