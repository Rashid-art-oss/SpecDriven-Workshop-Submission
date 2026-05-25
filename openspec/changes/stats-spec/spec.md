# Stats Endpoint Specification

## Overview
Add a new `/stats` endpoint to the FastAPI Reports API.

The endpoint should return aggregate statistics about reports.

---

## Requirements

### Endpoint
`GET /stats`

### Response Fields

The endpoint must return JSON containing:

- total_reports
- approved_reports
- rejected_reports
- pending_reports

---

## Example Response

```json
{
  "total_reports": 120,
  "approved_reports": 33,
  "rejected_reports": 25,
  "pending_reports": 30
}
