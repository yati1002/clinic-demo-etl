# Databricks notebook source
# MAGIC %md
# MAGIC # Simulate an upstream column rename (schema drift)
# MAGIC After this runs, `01_silver_visits` fails with `UNRESOLVED_COLUMN` for `insurance_plan_code`.
# MAGIC Run `11_restore_schema` to undo it.

# COMMAND ----------

dbutils.widgets.text("catalog", "demo_catalog")
dbutils.widgets.text("schema", "clinic_demo")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")

spark.sql(f"ALTER TABLE `{catalog}`.`{schema}`.visits RENAME COLUMN insurance_plan_code TO plan_code")
