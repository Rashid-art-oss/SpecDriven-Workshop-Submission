"""Reports query layer.

Pure functions that filter, sort, and paginate the in-memory dataset. Kept separate
from the HTTP layer (`main.py`) so it can be reused by any future export feature.
"""

from __future__ import annotations

from datetime import datetime
from typing import Iterable

from app.data import all_reports
from app.models import Report, ReportStatus


_SORTABLE_FIELDS = {"id", "title", "status", "owner", "amount", "created_at"}


def query(
    *,
    status: ReportStatus | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
    sort: str = "created_at",
    descending: bool = True,
) -> list[Report]:
    """Filter and sort reports. Pagination is applied by the caller."""

    if sort not in _SORTABLE_FIELDS:
        raise ValueError(f"Unsupported sort field: {sort!r}")

    rows: Iterable[Report] = all_reports()

    if status is not None:
        rows = (r for r in rows if r.status == status)
    if date_from is not None:
        rows = (r for r in rows if r.created_at >= date_from)
    if date_to is not None:
        rows = (r for r in rows if r.created_at <= date_to)

    return sorted(rows, key=lambda r: getattr(r, sort), reverse=descending)


def stats() -> dict[str, int]:
    """Return aggregate counts for total, approved, rejected, and pending reports."""

    rows = all_reports()
    approved = rejected = pending = 0
    for r in rows:
        if r.status == "approved":
            approved += 1
        elif r.status == "rejected":
            rejected += 1
        elif r.status == "pending":
            pending += 1

    return {
        "total_reports": len(rows),
        "approved_reports": approved,
        "rejected_reports": rejected,
        "pending_reports": pending,
    }
