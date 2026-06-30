import argparse, json
from pathlib import Path
from src.hybrid_rag import run_hybrid_rag

def main():
    p=argparse.ArgumentParser(); p.add_argument('--question', required=True); p.add_argument('--top-k', type=int, default=5); p.add_argument('--save-json', action='store_true'); args=p.parse_args()
    result=run_hybrid_rag(args.question, top_k=args.top_k)
    print('\nQUESTION:'); print(result['question']); print('\nANSWER:'); print(result['answer'])
    if args.save_json:
        out=Path('outputs/latest_query_result.json'); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(result, indent=2), encoding='utf-8'); print(f'\nSaved JSON result to: {out}')
if __name__=='__main__': main()
