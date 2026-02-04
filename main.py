import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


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

    # prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    client = genai.Client(api_key=api_key)
    request = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
    )

    if request.usage_metadata is not None:
        prompt_token_count = request.usage_metadata.prompt_token_count
        response_token_count = request.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {prompt}")

            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {response_token_count}")

        print(request.text)
    else:
        raise RuntimeError("API request failed.")


if __name__ == "__main__":
    main()
