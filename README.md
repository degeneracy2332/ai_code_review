
# AI Multi-Agent Code Review System (Enterprise+)

## Features
- Multi-Agent (Rule + AI hybrid)
- LLM Agent (plug-and-play)
- RAG-ready architecture
- FastAPI service
- CLI + API
- Patch generation
- Extensible plugin system

## Run
pip install -r requirements.txt
python cli.py --diff example.diff

## API
uvicorn api.server:app --reload
