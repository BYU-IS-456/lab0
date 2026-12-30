"""Step 1b: one raw model call, no tools, no agent.

    uv run step1_chat.py                                          # the same prompt, three times
    uv run step1_chat.py "How many e's are in nevertheless?"      # your own prompt
    uv run step1_chat.py --temperature 0                          # randomness turned down
    uv run step1_chat.py --think                                  # let the model think first

This talks to Ollama directly, so you can see the entire request: a model
name, a list of messages, and some options. That's all a model ever gets.
"""

import argparse
import json

import ollama

import config

PROMPT = "How many r's are in strawberry?"


def main() -> None:
    parser = argparse.ArgumentParser(description="Send the same prompt to the model three times.")
    parser.add_argument("prompt", nargs="?", default=PROMPT, help="what to ask; leave it out to ask about strawberry")
    parser.add_argument("--temperature", type=float, help="0 = least random; leave it out to use the model's default")
    parser.add_argument("--times", type=int, default=3, help="how many times to ask (default 3)")
    parser.add_argument("--think", action="store_true", help="let the model think before it answers (slower)")
    args = parser.parse_args()

    options = {"num_ctx": config.NUM_CTX}
    if args.temperature is not None:
        options["temperature"] = args.temperature

    request = {
        "model": config.MODEL,
        "messages": [{"role": "user", "content": args.prompt}],
        "options": options,
        "think": args.think,  # off unless you ask for it, to keep this quick
    }
    print("The entire request sent to the model:")
    print(json.dumps(request, indent=2))

    client = ollama.Client(host=config.OLLAMA_BASE_URL)
    for i in range(1, args.times + 1):
        response = client.chat(**request)
        print(f"\n--- answer {i} ({response.prompt_eval_count} tokens in, {response.eval_count} out) ---")
        if response.message.thinking:
            print(f"[thinking] {response.message.thinking.strip()}\n")
        print(response.message.content.strip())


if __name__ == "__main__":
    main()
