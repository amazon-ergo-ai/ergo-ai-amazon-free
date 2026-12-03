import argparse
import shlex


def build_vllm_command(checkpoint: str, tp: int, max_len: int, port: int) -> list[str]:
    return [
        "vllm",
        "serve",
        checkpoint,
        "--tensor-parallel-size",
        str(tp),
        "--max-model-len",
        str(max_len),
        "--enable-auto-tool-choice",
        "--port",
        str(port),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build vLLM launch command for Amazon Ergo")
    parser.add_argument("--checkpoint", default="Amazon-FMR/Ergo")
    parser.add_argument("--tp", type=int, default=8)
    parser.add_argument("--max-len", type=int, default=262144)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    cmd = build_vllm_command(args.checkpoint, args.tp, args.max_len, args.port)
    print(shlex.join(cmd))


if __name__ == "__main__":
    main()
