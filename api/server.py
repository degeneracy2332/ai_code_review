
from fastapi import FastAPI
from core.pipeline import ReviewPipeline

app = FastAPI()
pipeline = ReviewPipeline()

@app.post("/review")
def review(diff: str):
    with open("temp.diff","w") as f:
        f.write(diff)
    return {"result": pipeline.run("temp.diff")}
