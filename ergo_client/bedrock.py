import argparse
import json


def build_converse_request(model_id: str, prompt: str, max_tokens: int = 8192) -> dict:
    return {
        "modelId": model_id,
        "messages": [{"role": "user", "content": [{"text": prompt}]}],
        "inferenceConfig": {"maxTokens": max_tokens, "temperature": 0.2},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Format Amazon Bedrock Converse payload for Ergo-1.0")
    parser.add_argument("--model", default="amazon.ergo-1-0")
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--max-tokens", type=int, default=8192)
    args = parser.parse_args()
    payload = build_converse_request(args.model, args.prompt, args.max_tokens)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
