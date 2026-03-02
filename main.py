import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import *
from call_function import available_functions
from call_function import call_function
import argparse

def main():
    try:
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
    except Exception as e:
        raise RuntimeError("Failed to load environment variables. Please ensure the .env file exists and contains the GEMINI_API_KEY.") from e

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Generate content using the Gemini API.")
    parser.add_argument("user_prompt", type=str, help="Enter a prompt to generate content.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output.")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
        temperature=0
    )
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages, 
            config=config,
        )
        
        if response.candidates is not None and len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate.content)
    
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            if response.usage_metadata is not None:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            else:
                raise RuntimeError("Response does not contain usage metadata. Please check the API response for details.")


        function_calls = response.function_calls
        function_results = []
        if function_calls:
            for call in function_calls:
                function_call_result = call_function(call, verbose=args.verbose)
                if function_call_result.parts[0].function_response is None:
                    raise Exception(f"Function call did not return a response: {function_call_result}")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception(f"Function response does not contain a 'response' field: {function_call_result.parts[0].function_response}")
                print(f"Function call result: {function_call_result.parts[0].function_response.response}")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(response.text)
            return
        messages.append(types.Content(role="user", parts=function_results))
    
    print("Reached maximum number of iterations without a final response. Please check the API response and function calls for details.")
    exit(1)

if __name__ == "__main__":
    main()
