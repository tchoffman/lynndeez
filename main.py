import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f"Calling function: {function_call_part.name}")

    fxns = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    if function_call_part.name in fxns:
        result = fxns[function_call_part.name](working_directory="./calculator", **function_call_part.args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": result},
                )
            ],
        )
    
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )


def main():
    args = sys.argv[1:]
    verbose = False
    if '--verbose' in args:
        verbose = True
        args.remove('--verbose')
    if not args:
        print("Usage: python main.py <prompt> [--verbose]")
        sys.exit(1)
    prompt = " ".join(args)
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
            ]
    )

    final_response = ""
    
    for i in range(20):
        try:   
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], 
                    system_instruction=system_prompt
                )
            )

            for message in response.candidates:
                print(f"Candidate message: {message.content}")
                messages.append(message.content)

            if not response.function_calls:
                final_response = response.text
                print(f"Final response: {final_response}")
                break

            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, verbose=verbose)
                # The types.Content that we return from call_function should have a .parts[0].function_response.response within.
                if not function_call_result.parts[0].function_response.response:
                    raise ValueError(f"Function {function_call_part.name} did not return a valid response.")
                else:
                    messages.append(types.Content(
                        role="user",
                        parts=[
                            types.Part(text=str(function_call_result.parts[0].function_response.response))
                        ]
                    ))

                # If it does, and verbose was set, print the result of the function call like this:
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            if verbose:
                print(f"User prompt: {prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        except Exception as e:
            print(f"Error occurred: {e}")

    return final_response


if __name__ == "__main__":
    main()
