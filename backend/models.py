from pydantic import BaseModel, Field


class Issue(BaseModel):
    """Represents a single accessibility issue discovered in the audit."""

    id: str = Field(..., description="Stable identifier for the issue.")
    title: str = Field(..., description="Human-readable issue title.")
    severity: str = Field(
        default="info",
        description="Issue severity level (e.g., info, low, medium, high).",
    )
    description: str = Field(..., description="Detailed issue description.")
    recommendation: str = Field(
        ..., description="Suggested remediation for the identified issue."
    )


class AuditResult(BaseModel):
    """Top-level audit result grouped by accessibility category."""

    visual: list[Issue] = Field(default_factory=list)
    auditory: list[Issue] = Field(default_factory=list)
    motor: list[Issue] = Field(default_factory=list)
    cognitive: list[Issue] = Field(default_factory=list)
    ui_ux: list[Issue] = Field(default_factory=list)
