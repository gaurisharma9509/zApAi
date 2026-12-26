
from crewai import Task
from textwrap import dedent


class CustomTasks:

    def __tip_section(self):
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"

    def architecture_task(self, agent, tools, user_input):
      return Task(
        description=dedent(
            f"""
            Create a SIMPLE and CONCISE architecture for this problem:

            {user_input}

            Give only:
            1. Solution overview
            2. Main components
            3. Basic algorithm
            4. Short implementation plan

            Keep the response under 500 words.
            Do NOT write sample code.
            Do NOT use tools.
            """
        ),
        expected_output="A concise architecture description under 500 words.",
        agent=agent,
    )

    def implementation_task(self, agent, tools, context):
        return Task(
            description=dedent(
                """
                Implement the solution as per the architect's overview.

                Your final answer must include the code implementing the solution.

                You have access to tools which can read files, write files
                and create directories.
                """
            ),
            expected_output="Python code (py files) implementing the solution.",
            agent=agent,
            context=context
        )

    def testing_task(self, agent, tools, context):
        return Task(
            description=dedent(
                """
                Write and run test cases for the implemented code.

                Your final answer must include test scripts and test results.

                You have access to tools which can read files, write files
                and create directories.
                """
            ),
            expected_output="Test scripts and test document for the implemented code.",
            agent=agent,
            context=context
        )

    def reviewing_task(self, agent, tools, context):
        return Task(
            description=dedent(
                """
                Review the work done by each agent at each step.

                Your final answer must include feedback and necessary revisions.

                You should also explain how to run the application,
                which can be useful to the users.

                You have access to tools which can read files, write files
                and create directories.
                """
            ),
            expected_output=(
                "Feedback and revisions for each step of the process. "
                "Also provide final documentation explaining how to run "
                "the generated code."
            ),
            agent=agent,
            context=context
        )
