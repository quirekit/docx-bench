"""Registry of per-probe edit checks.

A check reads the original probe document and a product's ``edit/export-ops.docx`` and says whether the
probe's catalog ``op`` is reflected in the export. Verdicts:

- 保留: every action of the op is in the export.
- 部分: some actions are in the export, or the result differs from the op (say which in the note).
- 未体现: the export still holds the original state, or the target state is missing.
- 无法判定: the XML cannot settle it (a moved float, chart image, recomputed field); the note says what to look at.

Checks accept any reasonable way a product may write the target state (direct formatting or a new style,
attribute order, split runs), and judge the state, not the product's edit note.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .docx import Docx

VERDICTS = ("保留", "部分", "未体现", "无法判定")


@dataclass
class Result:
    """Outcome of one check."""

    verdict: str
    """One of VERDICTS."""
    note: str
    """One sentence on what was found."""


Check = Callable[[Docx, Docx], Result]
CHECKS: dict[str, Check] = {}


def check(probe_id: str) -> Callable[[Check], Check]:
    """Register a check for one probe.

    @param probe_id Probe id such as ``C01-03``.
    @returns Decorator that records the function.
    """
    def register(fn: Check) -> Check:
        CHECKS[probe_id] = fn
        return fn
    return register
