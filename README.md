# Daily Quote Generator

FastAPI microservice that fetches a single motivational quote from OpenAI, defaulting to consistency but supporting any theme you provide.

## Features
- `/quote` endpoint returns one short motivational quote.
- Optional `theme` lets you shift the focus (e.g., resilience, creativity).
- Minimal Python stack: single file app plus requirements for easy deployment.

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-your-key
uvicorn app:app --reload
```

## Example
Request:
```bash
curl -X POST http://127.0.0.1:8000/quote \
  -H "Content-Type: application/json" \
  -d '{ "theme": "consistency" }'
```
Response:
```json
{
  "theme": "consistency",
  "quote": "Consistency is the quiet drumbeat that turns effort into momentum."
}
```

## Future Ideas
- Schedule a background job to email or Slack the daily quote.
- Store previous quotes and avoid repeats per theme.
- Add simple web UI with copy/share buttons and theme presets.
