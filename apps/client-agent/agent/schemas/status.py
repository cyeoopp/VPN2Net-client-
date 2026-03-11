from pydantic import BaseModel


class AgentStatus(BaseModel):
    status: str | None = None
    last_action: str | None = None
