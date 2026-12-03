# Databricks notebook source
# MAGIC %md
# MAGIC # Undo the simulated column rename
# MAGIC Restores `insurance_plan_code` on the `visits` table so the ETL runs again.

# COMMAND ----------

dbutils.widgets.text("catalog", "demo_catalog")
dbutils.widgets.text("schema", "clinic_demo")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")

spark.sql(f"ALTER TABLE `{catalog}`.`{schema}`.visits RENAME COLUMN plan_code TO insurance_plan_code")
