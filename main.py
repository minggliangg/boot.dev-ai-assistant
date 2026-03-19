import argparse

import ollama

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Ollama")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    is_verbose = args.verbose

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if is_verbose:
        print(f"User prompt: {args.user_prompt}")
    generate_content(messages, is_verbose)


def generate_content(messages, is_verbose):
    for _ in range(20):
        response = ollama.chat(
            model="qwen3.5:4b",
            messages=messages,
            tools=available_functions,
        )

        message = response.get("message", {})
        messages.append(message)

        if is_verbose:
            print("Prompt tokens:", response.get("prompt_eval_count", "N/A"))
            print("Response tokens:", response.get("eval_count", "N/A"))

        tool_calls = message.get("tool_calls", [])

        if tool_calls:
            for tool_call in tool_calls:
                function_call_result = call_function(tool_call, is_verbose)

                messages.append(
                    {
                        "role": "tool",
                        "content": function_call_result,
                    }
                )
        else:
            print("Final response:")
            print(message.get("content", ""))
            return

    print("Maximum iterations (20) reached without a final response.")
    exit(1)


if __name__ == "__main__":
    main()
