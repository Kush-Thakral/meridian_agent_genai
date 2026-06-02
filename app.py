print("APP started")

from fastapi import FastAPI
from fastapi import Request
from fastapi import HTTPException

from fastapi.responses import HTMLResponse

from fastapi.staticfiles import StaticFiles

from fastapi.templating import Jinja2Templates


from src.schema import (
    HealthResponse,
    AgentInfoResponse,
    ChatRequest,
    ChatResponse,
)

from src.agent_with_tools import (
    call_agent,
    tools,
)


app = FastAPI(
    title="Financial Analyst Agent"
)


app.mount(
    "/static",
    StaticFiles(
        directory="./frontend/static"
    ),
    name="static"
)


templates = Jinja2Templates(
    directory="frontend/templates"
)


@app.get(
    "/",
    response_class=HTMLResponse,
)
def home(
    request: Request,
):

    return templates.TemplateResponse(
        request,
        "chat.html"
    )


@app.get(
    "/health",
    response_model=HealthResponse,
)
def health():

    return {
        "status": "healthy"
    }


@app.get(
    "/agent_info",
    response_model=AgentInfoResponse,
)
def agent_info():

    return {
        "model": "gpt-5-mini",
        "tools": [
            t.name
            for t in tools
        ]
    }


@app.post(
    "/main/chat",
    response_model=ChatResponse,
)
def chat(
    payload: ChatRequest,
):

    try:

        result = call_agent(
            payload.message
        )

        final_msg = result[
            "messages"
        ][-1]

        response = (
            final_msg.content
            if hasattr(
                final_msg,
                "content",
            )
            else str(final_msg)
        )

        return {
            "response": response
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )