from pydantic import BaseModel, ConfigDict, Field


class EmployeeCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    name: str = Field(min_length=1)
    department: str = Field(min_length=1)
    is_active: bool = True


class EmployeeResponse(BaseModel):
    id: int
    name: str
    department: str
    is_active: bool