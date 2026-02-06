import argparse
import os
import sys

from dotenv import load_dotenv
from google.genai import types

from generate_content import generate_content


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("No API key found")

    parser = argparse.ArgumentParser(description="chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    for _ in range(20):
        request, function_results = generate_content(api_key, messages, prompt, args)
        if request.candidates:
            for candidate in request.candidates:
                if candidate.content:
                    messages.append(candidate.content)
        if function_results:
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(request.text)
            break
        if _ == 19:
            print(
                "The model has failed to produce a response within the maximum number of iterations"
            )
            sys.exit(1)


if __name__ == "__main__":
    main()
