import argparse
import sys
from buddy.config import load_settings
from buddy.index import build_index
from buddy.openai_client import GeminiAdapter as OpenAIAdapter
from buddy.service import answer_question
from buddy.evaluation import evaluate


def main():
    parser = argparse.ArgumentParser(prog='buddy')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('index')
    ask = commands.add_parser('ask')
    ask.add_argument('question')
    commands.add_parser('eval')
    args = parser.parse_args()
    try:
        settings = load_settings()
        adapter = OpenAIAdapter(settings.api_key)
        if args.command == 'index':
            build_index(settings.docs_path, settings.index_path, adapter)
            print('Index built.')
            return 0
        def answer(question):
            return answer_question(question, adapter, settings.index_path, settings.threshold)
        if args.command == 'ask':
            print(answer(args.question).model_dump_json())
            return 0
        results = evaluate('evals/golden.jsonl', answer)
        passed = sum(not failures for _, failures in results)
        print(f'{passed}/{len(results)} passed ({100 * passed / len(results):.1f}%)')
        for case, failures in results:
            if failures:
                print(f"{case['id']}: {case['question']} ({', '.join(failures)})")
        return int(passed != len(results))
    except Exception:
        print('Unable to complete request. Check configuration, index, and provider access.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
