# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--db",required=True);a=p.parse_args()
    try:print(json.dumps(run(json.loads(Path(a.input).read_text()),a.db),indent=2))
    except (ValueError,TypeError,KeyError,OSError):p.error("invalid farm operation")
if __name__=="__main__":main()
