# Databricks notebook source
# MAGIC %md
# MAGIC # 02 Gold visit summary
# MAGIC Builds the weekly visit summary used by the Visit Summary dashboard.

# COMMAND ----------

# DBTITLE 1,Parameters
dbutils.widgets.text("catalog", "serverless_stable_8pe9mt_catalog")
dbutils.widgets.text("schema", "clinic_demo")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")

# COMMAND ----------

from pyspark.sql import functions as F

silver = spark.table(f"{catalog}.{schema}.silver_visits")

gold = (
    silver.withColumn("week_start", F.date_trunc("week", F.col("visit_date")).cast("date"))
    # Default so the dashboard never shows blanks
    .withColumn("insurance_plan_code", F.coalesce(F.col("insurance_plan_code"), F.lit("UNKNOWN")))
    .groupBy("week_start", "visit_type", "insurance_plan_code")
    .agg(F.count("*").alias("visit_count"))
)

gold.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{catalog}.{schema}.gold_visit_summary")