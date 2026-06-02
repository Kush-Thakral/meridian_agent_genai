from pydantic import BaseModel


class HealthResponse(BaseModel):

    status: str


class AgentInfoResponse(BaseModel):

    model: str

    tools: list[str]


class ChatRequest(BaseModel):

    message: str


class ChatResponse(BaseModel):

    response: str