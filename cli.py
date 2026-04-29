
from core.pipeline import ReviewPipeline
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--diff", required=True)
args = parser.parse_args()

pipeline = ReviewPipeline()
print(pipeline.run(args.diff))
