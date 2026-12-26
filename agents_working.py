import os
from groq import Groq


class CustomAgents:

    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "openai/gpt-oss-20b"

    def ask(self, system_prompt, user_prompt, max_tokens=800):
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

        return response.choices[0].message.content

    def architect(self, problem):
        return self.ask(
            """You are a Software Architect.
Create a simple and practical software architecture.
Be concise and easy to understand.
Do not write code.""",

            f"""Problem:
{problem}

Provide:
1. Solution overview
2. Main components
3. Basic algorithm
4. Short implementation plan

Keep it under 400 words.""",

            600
        )

    def programmer(self, problem, architecture):
        return self.ask(
            """You are a Software Programmer.
Write clean, simple and executable Python code.
Do not use tools.
Return only the implementation and a very short explanation.""",

            f"""Problem:
{problem}

Architect's plan:
{architecture}

Implement the solution.

Requirements:
- Give complete Python code.
- Keep the code simple.
- Make sure the code is executable.
- Do not use external APIs or unnecessary libraries.""",

            1000
        )

    def tester(self, problem, code):
        return self.ask(
            """You are a Software Tester.
Analyze the provided Python implementation.
Create simple test cases and determine whether the solution works.
Do not use tools.""",

            f"""Problem:
{problem}

Programmer's implementation:
{code}

Provide:
1. Test cases
2. Expected results
3. Actual/likely results
4. Bugs or issues found
5. Overall testing status

Keep it concise.""",

            800
        )

    def reviewer(self, problem, architecture, code, testing):
        return self.ask(
            """You are a senior Software Reviewer.
Review the complete development process.
Give concise and practical feedback.""",

            f"""Problem:
{problem}

Architecture:
{architecture}

Implementation:
{code}

Testing:
{testing}

Provide:
1. Architecture review
2. Code review
3. Testing review
4. Required improvements
5. Final verdict

Keep it under 500 words.""",

            700
        )