# Databricks notebook source
# MAGIC %md
# MAGIC # 01 Silver visits
# MAGIC Reads the application `visits` table and writes a cleaned `silver_visits` table.

# COMMAND ----------

# DBTITLE 1,Parameters
dbutils.widgets.text("catalog", "serverless_stable_8pe9mt_catalog")
dbutils.widgets.text("schema", "clinic_demo")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")

# COMMAND ----------

from pyspark.sql import functions as F

visits = spark.table(f"{catalog}.{schema}.visits")

silver = (
    visits.select(
        "visit_id",
        "patient_id",
        "visit_type",
        "insurance_plan_code",
        "source_channel",
        "visit_date",
    )
    .dropDuplicates(["visit_id"])
    .withColumn("visit_type", F.trim("visit_type"))
)

silver.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{catalog}.{schema}.silver_visits")