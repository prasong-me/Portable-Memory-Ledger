from datetime import datetime
from pydantic import BaseModel, Field, HttpUrl

class HealthResponse(BaseModel):
    status: str
    database: str

class KnowledgeCreate(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    body: str = Field(min_length=1)
    source_url: HttpUrl | None = None

class KnowledgeRead(BaseModel):
    id: str
    title: str
    body: str
    source_url: str | None
    content_sha256: str
    created_at: datetime
    model_config = {"from_attributes": True}

class CapabilityCreate(BaseModel):
    name: str = Field(pattern=r"^[a-z][a-z0-9_]{1,79}$")
    description: str = Field(min_length=1, max_length=500)
    input_schema: dict = Field(default_factory=dict)

class ExtensionProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    slug: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$", max_length=100)
    description: str = ""
    target_type: str = "mcp-python"
    capabilities: list[CapabilityCreate] = Field(default_factory=list)

class CapabilityRead(BaseModel):
    id: str
    name: str
    description: str
    input_schema: dict
    model_config = {"from_attributes": True}

class ExtensionProjectRead(BaseModel):
    id: str
    name: str
    slug: str
    description: str
    target_type: str
    created_at: datetime
    capabilities: list[CapabilityRead]
    model_config = {"from_attributes": True}
