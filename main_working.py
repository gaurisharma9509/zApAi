import warnings
warnings.filterwarnings("ignore")

import os
from decouple import config
from agents import CustomAgents


# Load Groq API key
os.environ["GROQ_API_KEY"] = config("GROQ_API_KEY")


class CustomCrew:

    def __init__(self, user_input):
        self.user_input = user_input

    def run(self):

        agents = CustomAgents()

        print("\n" + "=" * 60)
        print("🤖 DEVYAN - AI SOFTWARE DEVELOPMENT CREW")
        print("=" * 60)

        # --------------------------------------------------
        # 1. ARCHITECT
        # --------------------------------------------------

        print("\n[1/4] 🏗️ Software Architect is working...\n")

        architecture = agents.architect(
            self.user_input
        )

        print("----- ARCHITECT OUTPUT -----")
        print(architecture)

        # --------------------------------------------------
        # 2. PROGRAMMER
        # --------------------------------------------------

        print("\n[2/4] 👨‍💻 Software Programmer is working...\n")

        code = agents.programmer(
            self.user_input,
            architecture
        )

        print("----- PROGRAMMER OUTPUT -----")
        print(code)

        # --------------------------------------------------
        # 3. TESTER
        # --------------------------------------------------

        print("\n[3/4] 🧪 Software Tester is working...\n")

        testing = agents.tester(
            self.user_input,
            code
        )

        print("----- TESTER OUTPUT -----")
        print(testing)

        # --------------------------------------------------
        # 4. REVIEWER
        # --------------------------------------------------

        print("\n[4/4] 🔍 Software Reviewer is working...\n")

        review = agents.reviewer(
            self.user_input,
            architecture,
            code,
            testing
        )

        print("----- REVIEWER OUTPUT -----")
        print(review)

        print("\n" + "=" * 60)
        print("✅ DEVYAN DEVELOPMENT PROCESS COMPLETED")
        print("=" * 60)

        return {
            "architecture": architecture,
            "code": code,
            "testing": testing,
            "review": review
        }


if __name__ == "__main__":

    print("\n####### Welcome to Devyan #######")
    print("---------------------------------")

    user_input = input(
        "What problem do you want me to solve?\n"
    )

    crew = CustomCrew(user_input)

    result = crew.run()

    print("\n\n########################")
    print("## Devyan Run Complete")
    print("########################")