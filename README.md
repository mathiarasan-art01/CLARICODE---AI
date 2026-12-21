<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,45:0f172a,100:0891b2&height=220&section=header&text=ClariCode&fontSize=64&fontColor=E0F2FE&fontAlignY=38&desc=Understand%20Code.%20Debug%20Smarter.%20Build%20Confidence.&descAlignY=60&descSize=17&animation=fadeIn" width="100%" alt="ClariCode animated header"/>

<a href="https://github.com/mathiarasan-art01/CLARICODE---AI">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&pause=1100&color=38BDF8&center=true&vCenter=true&width=720&lines=AI-Powered+Code+Learning+Platform;Understand+errors%2C+not+just+fix+them;Code+Analysis+%7C+AI+Mentor+%7C+Online+Compiler;Learn.+Debug.+Practice.+Improve." alt="Animated ClariCode tagline"/>
</a>

<br/>

[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/mathiarasan-art01/CLARICODE---AI)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask-000000?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![JavaScript](https://img.shields.io/badge/Frontend-Vanilla_JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=111827)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

</div>

---

## `01` — Project Overview

**ClariCode** is an AI-powered code learning and assistance platform designed to help learners understand source code, identify programming errors, and improve their problem-solving skills.

Instead of treating an error message as the final answer, ClariCode aims to explain what went wrong, why it happened, and how the code can be improved. Users can submit code for analysis, interact with an AI mentor, and access online compilation features through an integrated development workflow.

> **Core idea:** Move from simply correcting code to understanding the logic behind the correction.

## `02` — Why ClariCode?

Programming learners often face challenges such as unclear compiler errors, difficulty locating bugs, and switching between multiple tools to understand and test code.

ClariCode brings key learning and development utilities into one workspace:

- **Understand errors:** Get AI-assisted explanations for code issues.
- **Learn interactively:** Ask the AI mentor questions about programming concepts and code.
- **Test code:** Use the online compiler integration where configured.
- **Explore conversions:** Use code conversion functionality where supported by the configured services.
- **Practice actively:** Submit practice solutions and receive feedback through the available practice workflow.

## `03` — Core Modules

<table>
<tr>
<td width="50%" valign="top">

### 🧠 AI Code Analysis
- Accepts source code for analysis.
- Helps identify errors and suspicious code patterns.
- Provides explanations and improvement guidance.
- Supports a learning-oriented debugging workflow.

</td>
<td width="50%" valign="top">

### 💬 AI Mentor
- Interactive programming assistance.
- Ask questions about code and concepts.
- Helps explain logic and debugging approaches.
- Uses the configured language-model service.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⚙️ Online Compiler
- Compiler integration through the available compiler modules.
- Supports execution workflows based on the configured provider.
- Helps users test code without switching tools.

</td>
<td width="50%" valign="top">

### 🔁 Code Conversion
- Code conversion module and integration layer.
- Designed to support translation between supported programming languages.
- Availability depends on the configured conversion provider and implementation.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧩 Practice Submission
- Practice submission route.
- Provides a workflow for submitting solutions.
- Can be extended with evaluation and progress features.

</td>
<td width="50%" valign="top">

### 🧹 Validation & Formatting
- Input validation utilities.
- Code formatting support.
- Error analysis helpers for clearer feedback.

</td>
</tr>
</table>

## `04` — Technology Stack

<div align="center">

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Backend | Python, Flask |
| API Structure | Flask route modules |
| AI Integration | Groq API, LLaMA model (as configured) |
| Compiler Integration | Judge0 / OneCompiler integration modules |
| Configuration | python-dotenv |
| Development | Git, GitHub, VS Code |

</div>

### Technology badges

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,flask,html,css,js,git,github,vscode" alt="Technology stack icons"/>
</p>

## `05` — System Architecture

```mermaid
flowchart TD
    A[User] --> B[ClariCode Web Interface]
    B --> C[Flask Application]
    C --> D[Route Modules]
    D --> E[Code Analysis]
    D --> F[AI Mentor]
    D --> G[Compiler Integration]
    D --> H[Practice Submission]
    D --> I[Code Conversion]
    E --> J[Validation and Error Analysis]
    F --> K[Configured AI Provider]
    G --> L[Configured Compiler Provider]
    I --> M[Configured Conversion Service]
    J --> N[Structured Response]
    K --> N
    L --> N
    M --> N
    H --> N
    N --> B
```

The browser communicates with the Flask backend. Route modules direct requests to the relevant analysis, mentor, compiler, conversion, or practice functionality. External AI and compiler services require valid credentials and provider configuration.

## `06` — Project Structure

The following is a cleaned overview of the supplied project structure. Virtual-environment files, Git internals, and Python cache files are intentionally excluded.

```text
ClariCode/
│
├── app.py
├── config.py
├── llm_engine.py
├── error_analyzer.py
├── formatter.py
├── validator.py
├── compiler.py
├── compiler_engine.py
├── compiler.js
├── code_converter.py
├── onecompiler_integration.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── routes/
│   ├── __init__.py
│   ├── analyze_code.py
│   ├── chat.py
│   ├── compiler.py
│   ├── convert_code.py
│   └── submit_practice.py
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
└── backend/
    ├── app.py
    ├── config.py
    ├── llm_engine.py
    ├── error_analyzer.py
    ├── formatter.py
    ├── validator.py
    ├── requirements.txt
    ├── routes/
    │   ├── __init__.py
    │   ├── analyze_code.py
    │   ├── chat.py
    │   └── submit_practice.py
    ├── static/
    │   ├── script.js
    │   └── style.css
    └── templates/
        └── index.html
```

> **Project structure note:** The supplied tree contains both root-level application modules and a `backend/` directory with another set of backend modules. The active entry point and route registration should be confirmed from the version being run locally. This README does not assume that both copies are used at runtime.

## `07` — Getting Started

### Prerequisites

- Python 3.10 or later
- pip
- Git
- A supported AI provider API key
- Compiler/conversion provider credentials if those integrations are enabled

### 1. Clone the repository

```bash
git clone https://github.com/mathiarasan-art01/CLARICODE---AI.git
cd CLARICODE---AI
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

If the root `requirements.txt` is the one used by your application:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you run the backend copy instead, install its requirements file:

```bash
pip install -r backend/requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file in the configuration directory expected by your active application. Use the variable names referenced by your `config.py` and `llm_engine.py`.

Example template (replace the names with the exact variables your code reads):

```env
# AI provider
GROQ_API_KEY=your_groq_api_key

# Add compiler or conversion provider credentials
# JUDGE0_API_KEY=your_judge0_api_key
# ONECOMPILER_API_KEY=your_onecompiler_api_key
```

**Security:** Never commit `.env` files, API keys, access tokens, or passwords. Keep real credentials in your local environment or deployment secret manager. Commit only a sanitized `.env.example` file.

### 5. Run the application

The exact launch command depends on which Flask entry point is active. For the root-level application:

```bash
python app.py
```

If your backend entry point is configured separately:

```bash
python backend/app.py
```

Open the local URL printed by Flask in your terminal (commonly `http://127.0.0.1:5000/` if the application uses Flask's default port).

## `08` — Configuration & Integration Notes

ClariCode uses external services for AI and compiler-related workflows. Before using those modules:

1. Create credentials with the provider you intend to use.
2. Add the credentials to your local environment.
3. Confirm that the environment variable names match the code.
4. Check provider model names, API endpoints, request formats, and usage limits.
5. Handle missing credentials and provider errors gracefully.

The actual set of supported languages, compiler runtimes, and conversion pairs depends on the provider configuration and implementation in this repository.

## `09` — Security Practices

- Keep `.env` out of version control.
- Rotate any API key that has accidentally been exposed.
- Never place secrets directly in Python or JavaScript source files.
- Validate user-submitted code and request payloads.
- Apply sensible request-size and execution-time limits.
- Treat code execution as untrusted input; use a secure, isolated compiler service rather than executing arbitrary user code directly on the application server.
- Avoid returning raw internal exceptions or secret configuration values to the browser.

## `10` — Development Roadmap

Potential improvements for future iterations:

- [ ] Add automated tests for analysis and API routes.
- [ ] Improve structured, line-level diagnostic feedback.
- [ ] Add user accounts and saved learning history.
- [ ] Add practice progress tracking and topic-wise challenges.
- [ ] Expand supported language and compiler configurations.
- [ ] Add rate limiting, request validation, and robust error handling.
- [ ] Add deployment configuration and CI checks.
- [ ] Add screenshots and a short product walkthrough.

## `11` — Contributing

Contributions, suggestions, and issue reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make focused changes.
4. Test the affected functionality.
5. Commit with a clear message.
6. Open a pull request describing the change.

```bash
git checkout -b feature/your-feature
git add .
git commit -m "feat: describe your update"
git push origin feature/your-feature
```

## `12` — Project Information

**Project:** ClariCode — AI-Powered Code Learning Platform  
**Repository:** [mathiarasan-art01/CLARICODE---AI](https://github.com/mathiarasan-art01/CLARICODE---AI)  
**Primary focus:** AI-assisted programming education, debugging, and code practice.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0891b2,55:0f172a,100:020617&height=120&section=footer" width="100%" alt="Animated footer"/>

**ClariCode** · Understand the logic. Improve the code. Keep learning.

</div>
