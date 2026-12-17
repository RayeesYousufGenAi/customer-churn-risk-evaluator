# Interview Preparation — `customer-churn-risk-evaluator`

- **Category:** Business and Project Management
- **Target Role:** Business Operations Analyst
- **Problem Solved:** Scores B2B SaaS account renewal risk from 30-day SLA breaches, open P1 escalations, and weekly active usage percentage.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
