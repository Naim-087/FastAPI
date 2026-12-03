from typing import Literal

from pydantic import(

    BaseModel,
    ConfigDict,
    Field,
    Filed,
    model_validator
)

# Allowed priority values
Priority = Literal["low", "medium", "high"]


# ==========================================
# 1. CREATE TASK (POST)
# ==========================================

class TaskCreate(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=150
    )

    description: str | None = None

    completed: bool = False

    priority: Priority = "medium"


# ==========================================
# 2. REPLACE TASK (PUT)
# ==========================================

class TaskReplace(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=150
    )

    description: str | None

    completed: bool

    priority: Priority


# ==========================================
# 3. PARTIAL UPDATE (PATCH)
# ==========================================

class TaskPatch(BaseModel):

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=150
    )

    description: str | None = None

    completed: bool | None = None

    priority: Priority | None = None

    @model_validator(mode="after")
    def validate_fields(self):

        for field in ("title", "completed", "priority"):

            if (
                field in self.model_fields_set
                and getattr(self, field) is None
            ):
                raise ValueError(
                    f"{field} cannot be null"
                )

        return self


# ==========================================
# 4. RESPONSE SCHEMA
# ==========================================

class TaskRead(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    title: str

    description: str | None

    completed: bool

    priority: Priority
