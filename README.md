# zApAi
### AI-Powered Software Development Assistant

**From problem understanding to code generation and review — powered by specialized AI agents.**

## 🚀 About the Project

zApAi is an AI-powered software development assistant designed to simplify the software development process using a role-based multi-agent workflow.

Instead of relying on a single AI response, zApAi divides the development process into four specialized roles: Architect, Programmer, Tester, and Reviewer.

Each agent handles a specific stage of the workflow, helping transform a user's problem statement into a structured, generated, and reviewed code solution.
![Video Description](gif.png)
## ✨ Key Features

- **Requirement Analysis:** Understands the user's problem statement.
- **Software Architecture:** Generates a structured solution design and implementation plan.
- **AI Code Generation:** Produces Python code based on the proposed architecture.
- **Code Analysis:** Identifies potential issues and suggests test cases.
- **AI Code Review:** Reviews the architecture, generated code, and testing analysis.
- **Sequential Agent Workflow:** Connects all four specialized roles into one development pipeline.

## 🧠 Multi-Agent Architecture

zApAi follows a sequential workflow in which each agent receives relevant information from the previous stage.

### The Four Specialized Agents

**1. Architect Agent**

- Understands the problem statement.
- Identifies the main components.
- Designs the software architecture.
- Creates an implementation plan.

**2. Programmer Agent**

- Uses the proposed architecture.
- Generates Python code.
- Focuses on producing a complete implementation.

**3. Tester Agent**

- Analyzes the generated code.
- Suggests test cases and expected results.
- Identifies potential errors and improvements.

**4. Reviewer Agent**

- Reviews the architecture and generated code.
- Evaluates the testing analysis.
- Suggests improvements and provides a final review.

## 🔄 System Workflow

User Problem → Architect → Programmer → Tester → Reviewer → Final Reviewed Solution

![zApAi Architecture](architecture.png)

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM API Provider | Groq |
| Language Model | GPT-OSS-20B |
| API Integration | Groq Python SDK |
| Environment Configuration | python-decouple |
| Application Interface | Command Line Interface |

## 📁 Project Structure

```text
zApAi/
│
├── agents.py
├── agents_working.py
├── main.py
├── main_working.py
├── tasks.py
├── tasks_working.py
├── requirements.txt
├── README.md
├── MODELFILE
├── architecture.png
├── gif.png
├── img.png
│
└── tools/
    ├── directory_write.py
    ├── file_read.py
    └── file_write.py
```

## ⚙️ Installation & Setup

Follow these steps to run zApAi on your local machine.

### Prerequisites

Before getting started, make sure you have:

- Python installed.
- A Groq account and API key.
- Git installed (for cloning the repository).

### Step 1: Clone the Repository

Open your terminal and run:

```bash
git clone <YOUR-REPOSITORY-HTTPS-URL>
```

To get this URL, open the zApAi GitHub repository, click the green **Code** button, select **HTTPS**, and copy the URL.

### Step 2: Navigate to the Project Directory

```bash
cd zapai
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install groq python-decouple
```

### Step 6: Configure Your API Key

Create a file named `.env` in the root directory of the project.

Add your Groq API key:

```env
GROQ_API_KEY=your_actual_api_key
```

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### Step 7: Run zApAi

Start the application using:

```bash
python main.py
```

Enter the problem you want zApAi to solve when prompted.

## 💻 How It Works

1. The user enters a software development problem.
2. The Architect Agent analyzes the requirements and creates a design.
3. The Programmer Agent generates the implementation.
4. The Tester Agent analyzes the generated code and proposes test cases.
5. The Reviewer Agent evaluates the overall solution and suggests improvements.

The application displays the outputs produced at each stage.

## ⚠️ Current Limitations

- The application currently operates through a command-line interface.
- The Tester Agent performs AI-based code analysis; it does not execute the generated code.
- Automated debugging and execution are not yet integrated.

## 🔮 Future Scope

- Integration of actual code execution in a controlled environment.
- Automated test execution and validation.
- Iterative debugging and code refinement.
- Web-based user interface.
- Project file generation and downloadable outputs.
- Improved agent communication and execution monitoring.

## 🎯 Project Objective

The objective of zApAi is to make software development more structured and accessible by breaking down complex development tasks into specialized AI-driven stages.

By combining requirement analysis, architecture design, code generation, testing analysis, and review, zApAi demonstrates how role-based AI agents can assist in the software development lifecycle.

---

**Developed as an AI-powered software development project.**
