from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI(title="Daily Quote Generator", version="1.0.0")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class QuoteRequest(BaseModel):
    theme: str | None = None


class QuoteResponse(BaseModel):
    theme: str
    quote: str


BASE_PROMPT = "Give me one short motivational quote about consistency."


@app.post("/quote", response_model=QuoteResponse)
async def generate_quote(payload: QuoteRequest | None = None):
    theme = (payload.theme.strip() if payload and payload.theme else "consistency")
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="Missing OPENAI_API_KEY")

    prompt = BASE_PROMPT if theme == "consistency" else (
        "Give me one short motivational quote about " + theme + "."
    )

    try:
        completion = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.6,
        )
    except Exception as exc:  # pragma: no cover - demo exception bubble
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    quote = completion.output[0].content[0].text.strip().strip('"')
    return QuoteResponse(theme=theme, quote=quote)


@app.get("/")
async def root():
    return {"message": "POST /quote with optional {theme}"}
