import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


from prompts import system_prompt
from call_functions import available_functions, call_function


def main():
    load_dotenv()

    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    if not args:
        print("Usage: python main.py 'your prompt here [--verbose]' ")
    prompt_input = " ".join(args)

    verbose = "--verbose" in sys.argv

    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    if verbose:
        print(f"User prompt: {prompt_input}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt_input)]),
    ]

    response = generate_content_loop(client, messages, verbose)
    print(response)


def generate_content_loop(client, messages, verbose):
    i = 0
    while i < 20:
        i += 1

        try:
            response = generate_content(client, messages, verbose)
            if response:
                print(f"Response: {response}")
                return

        except Exception as e:
            return f"Error during content generation: {e}"
    return "Failed to generate content after multiple attempts."


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    candiates = response.candidates
    for candidate in candiates:
        messages.append(candidate.content)

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text
    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        messages.append(function_call_result)

        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("No response from function")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])
    if not function_responses:
        raise Exception("no function responses generated, exiting ")


if __name__ == "__main__":
    main()
