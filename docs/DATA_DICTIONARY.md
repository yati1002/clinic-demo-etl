# Data dictionary: visit fields

Last updated for release 4.1.

| Concept | UI field (`clinic-demo-ui`) | API request field | Java DTO field (`VisitDto`) | App DB column (`visits`) | Silver (`silver_visits`) | Gold (`gold_visit_summary`) |
|---------|-----------------------------|-------------------|-----------------------------|--------------------------|--------------------------|-----------------------------|
| Patient | `patientId` | `patientId` | `patientId` | `patient_id` | `patient_id` | not carried |
| Visit type | `visitType` | `visitType` | `visitType` | `visit_type` | `visit_type` | `visit_type` |
| Insurance plan | `insurancePlanCode` | `insurancePlanCode` | `insurancePlanCode` | `insurance_plan_code` | `insurance_plan_code` | `insurance_plan_code` |
| Visit date | set by the API | n/a | n/a | `visit_date` | `visit_date` | `week_start` (week of the visit) |
| Source | set by the API | n/a | n/a | `source_channel` | `source_channel` | not carried |

## Gold table rules

- `gold_visit_summary` has one row per week, visit type and insurance plan.
- A missing insurance plan is shown as `UNKNOWN` so the dashboard never shows blanks.
