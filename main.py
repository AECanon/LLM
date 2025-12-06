# main.py

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.registry import available_functions
from functions.call_function import call_function


# Load environment
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def extract_function_calls(candidate):
    """
    Gemini 2 returns function calls inside content.parts[*].
    We must scan all parts to find them.
    """
    calls = []
    for part in candidate.content.parts:
        if part.function_call:
            calls.append(part.function_call)
    return calls


def main():
    # ---- Parse CLI ----
    if len(sys.argv) < 2:
        print("Error: No prompt provided.")
        sys.exit(1)

    verbose = "--verbose" in sys.argv
    args_without_flags = [a for a in sys.argv[1:] if not a.startswith("--")]

    if not args_without_flags:
        print("Error: No prompt provided.")
        sys.exit(1)

    prompt = " ".join(args_without_flags)

    # ---- Initial message ----
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=prompt)]
        )
    ]

    MAX_STEPS = 20

    for step in range(MAX_STEPS):

        if verbose:
            print(f"\n=== Gemini Step {step + 1} ===")

        # ---- Call Gemini ----
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        # ---- Token usage ----
        usage = response.usage_metadata
        if usage is None:
            raise RuntimeError("API returned no usage metadata (request failed).")

        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")

        # ---- Check candidates ----
        candidates = response.candidates or []
        if not candidates:
            raise RuntimeError("Gemini returned zero candidates.")

        model_finished = False

        for candidate in candidates:

            # Add model response to messages
            messages.append(candidate.content)

            # ---- Detect function calls correctly ----
            function_calls = extract_function_calls(candidate)

            if function_calls:
                for fc in function_calls:
                    if verbose:
                        print(f"\nFunction requested: {fc.name}({fc.args})")

                    # Call Python tool
                    tool_result = call_function(fc, verbose=verbose)

                    # Validate output
                    try:
                        _ = tool_result.parts[0].function_response.response
                    except Exception:
                        raise RuntimeError(
                            "Tool did not return valid function_response.response"
                        )

                    # Add tool result message to conversation
                    messages.append(tool_result)

            else:
                # No function calls → final answer
                if response.text:
                    print("\n" + response.text)
                    model_finished = True

        if model_finished:
            if verbose:
                print("\n[Agent finished]")
            break

    else:
        print("Stopped after 20 iterations (infinite loop safety).")


if __name__ == "__main__":
    main()
