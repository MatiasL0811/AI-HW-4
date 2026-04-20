# LLM API Experiment

## Overview
This project demonstrates how to interact with a Large Language Model (LLM) using code instead of a web interface. The OpenAI Python SDK was used to send prompts and receive responses.

## Code
The script `hw.py` sends prompts to the model programmatically and prints the responses.

## Prompts Used
1. Explain recursion in one sentence.
2. Explain recursion like I'm 5 years old.

## Observations
The model adapts its response based on the prompt. The first prompt results in a concise and technical explanation, while the second produces a simpler and more beginner-friendly explanation.

## Notes
The API request was successfully implemented. However, an "insufficient quota" error was encountered, which indicates that the request reached the API but could not be processed due to account limitations.

## How to Run
1. Install dependencies:
