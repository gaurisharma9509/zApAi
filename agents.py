import os
from groq import Groq


class CustomAgents:

    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "openai/gpt-oss-20b"

    def ask(self, system_prompt, user_prompt, max_tokens=2000):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0.2,
            max_tokens=max_tokens
        )

        print("\n[DEBUG] Finish reason:", response.choices[0].finish_reason)

        return response.choices[0].message.content

    def architect(self, problem):
        return self.ask(
            """You are a Software Architect.
Create a practical software architecture.
Be concise and easy to understand.
Do not write code.""",

            f"""Problem:
{problem}

Provide only:
1. Solution overview
2. Main components
3. Basic algorithm
4. Short implementation plan

Keep the response concise and under 300 words.
Do not write sample code.
Do not use tools.""",

            1200
        )

    def programmer(self, problem, architecture):
        return self.ask(
            """You are a Software Programmer.
Write complete, clean, simple and executable Python code.
Do not use tools.
Return the complete implementation.
Do not truncate or omit any part of the code.
Keep the explanation extremely short.""",

            f"""Problem:
{problem}

Architect's plan:
{architecture}

Implement the complete solution.

Requirements:
- Give COMPLETE Python code.
- The code must be executable.
- Do not provide partial code.
- Do not replace code with phrases such as "rest of the code".
- Do not omit important functions.
- Do not use external APIs or unnecessary libraries.
- Keep the explanation extremely short.
- Put the complete implementation in one Python code block.""",

            4000
        )

    def tester(self, problem, code):
        return self.ask(
            """You are a Software Tester.
Analyze the provided Python implementation.
Do not reproduce or rewrite the code.
Give a short and practical testing report.""",

            f"""Problem:
{problem}

Python implementation:
{code}

Return ONLY these 5 sections:

1. Test Cases:
Give 3 simple test cases.

2. Expected Results:
Give the expected result for each test case.

3. Likely Results:
State whether the implementation is likely to pass each test.

4. Issues:
List only important bugs or problems found.

5. Testing Status:
Write PASS, FAIL, or NEEDS IMPROVEMENT with one short reason.

Important:
- Do NOT repeat the Python code.
- Do NOT create long test scripts.
- Do NOT rewrite the implementation.
- Do NOT provide unnecessary explanations.
- Keep the complete response under 500 words.""",

            2500
        )

    def reviewer(self, problem, architecture, code, testing):
        return self.ask(
            """You are a senior Software Reviewer.
Review the complete software development process.
Give concise and practical feedback.
Do not reproduce the complete source code.""",

            f"""Problem:
{problem}

Architecture:
{architecture}

Implementation:
{code}

Testing Report:
{testing}

Provide ONLY these sections:

1. Architecture Review
Give 2-3 short points.

2. Code Review
Give 2-3 short points.

3. Testing Review
Give 2-3 short points based on the testing report.

4. Required Improvements
List the most important improvements.

5. Final Verdict
Give a clear final verdict in 2-3 sentences.

Important:
- Do NOT repeat the complete Python code.
- Do NOT generate new code.
- Do NOT give unnecessary explanations.
- Keep the response concise and under 500 words.""",

            1800
        )