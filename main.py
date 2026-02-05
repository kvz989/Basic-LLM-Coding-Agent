import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

import prompts
from call_functions import available_functions, call_function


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
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=prompts.system_prompt,
            temperature=0,
        ),
    )

    if request.usage_metadata is not None:
        prompt_token_count = request.usage_metadata.prompt_token_count
        response_token_count = request.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {prompt}")

            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {response_token_count}")

        if request.function_calls:
            function_results = []
            for function_call in request.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception("types.Content object has empty .parts list")
                else:
                    function_response = function_call_result.parts[0].function_response
                    if not function_response:
                        raise Exception("parts[0].function_response is empty")
                    else:
                        response = function_response.response
                        if not response:
                            raise Exception("function response is empty")
                        else:
                            # print("adding to function results")
                            function_results.append(function_call_result.parts[0])
                            if args.verbose:
                                print(
                                    f"-> {function_call_result.parts[0].function_response.response}"
                                )

        print(request.text)
    else:
        raise RuntimeError("API request failed.")


if __name__ == "__main__":
    main()
