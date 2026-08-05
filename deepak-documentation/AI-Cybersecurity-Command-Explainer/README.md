# 🛡️ AI Cybersecurity Command Explainer

## Overview

The **AI Cybersecurity Command Explainer** is a Python-based application designed to help **SOC analysts, cybersecurity engineers, penetration testers, and cybersecurity students** understand cybersecurity commands through structured, AI-assisted explanations.

The application accepts commands such as **nmap**, **ssh**, **tcpdump**, **netstat**, **hydra**, and many others. It first searches a **local knowledge base** containing predefined command information. If the command is not available locally, it automatically queries **Google Gemini AI** to generate a detailed explanation.

The project demonstrates modular software engineering principles, AI integration, command parsing, validation, unit testing, and an interactive web interface built using **Streamlit**.

---

# Business Background

Cybersecurity professionals frequently use command-line tools during security assessments, incident response, digital forensics, and network monitoring. Understanding command syntax, options, and security implications often requires significant experience.

The AI Cybersecurity Command Explainer automates this learning process by providing structured explanations for cybersecurity commands, including:

* Command description
* Syntax
* Flag analysis
* Expected output
* Security implications
* MITRE ATT&CK mapping
* Defensive guidance
* Security best practices

The project is designed as a standalone module that can later integrate into the **Digital Fort** cybersecurity platform.

---

# Features

* ✅ Command validation
* ✅ Command parsing
* ✅ Local cybersecurity knowledge base
* ✅ Google Gemini AI integration
* ✅ Automatic AI fallback
* ✅ Command syntax explanation
* ✅ Flag analysis (Local Knowledge Base)
* ✅ Expected output explanation
* ✅ Security implications
* ✅ MITRE ATT&CK mapping
* ✅ Defensive guidance
* ✅ Security best practices
* ✅ Interactive Streamlit web interface
* ✅ Unit testing using Pytest

---

# Project Structure

```text
Command-Explainer/
│
├── data/
│   └── commands.json
│
├── docs/
│   └── architecture_diagram.png
│
├── screenshots/
│
├── src/
│   ├── __init__.py
│   ├── ai_engine.py
│   ├── app.py
│   ├── command_service.py
│   ├── knowledge_base.py
│   ├── parser.py
│   └── validator.py
│
├── tests/
│   ├── conftest.py
│   ├── test_command_service.py
│   ├── test_knowledge_base.py
│   ├── test_parser.py
│   └── test_validator.py
│
├── .env
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Technologies Used

| Technology        | Purpose                           |
| ----------------- | --------------------------------- |
| Python 3.12       | Core programming language         |
| Streamlit         | Web application interface         |
| Google Gemini API | AI-generated command explanations |
| JSON              | Local command knowledge base      |
| python-dotenv     | Environment variable management   |
| Pytest            | Unit testing                      |

---

# Application Workflow

The application follows a modular workflow to process and explain cybersecurity commands.

### Step 1 – User Input

The user enters a cybersecurity command through the Streamlit interface.

Example:

```bash
nmap -A scanme.nmap.org
```

↓

### Step 2 – Command Validation

The Validator verifies that the input is syntactically valid before processing.

↓

### Step 3 – Command Parsing

The Parser extracts:

* Tool name
* Flags
* Targets

Example:

```json
{
  "tool": "nmap",
  "flags": ["-A"],
  "targets": ["scanme.nmap.org"]
}
```

↓

### Step 4 – Command Service

The Command Service determines where the explanation should come from.

* Search Local Knowledge Base
* If unavailable, query Gemini AI

↓

### Step 5 – Generate Explanation

The application returns structured information including:

* Description
* Syntax
* Flag Analysis
* Expected Output
* Security Implications
* MITRE ATT&CK Mapping
* Defensive Guidance
* Best Practices

↓

### Step 6 – Display Results

The explanation is displayed in the Streamlit interface using expandable sections for improved readability.

---

# System Architecture

The AI Cybersecurity Command Explainer follows a modular architecture where each component has a single responsibility.

User commands are validated and parsed before being processed by the Command Service. The service first searches the local knowledge base (`commands.json`). If the command is unavailable locally, the request is forwarded to Google Gemini AI. The generated explanation is then displayed through the Streamlit interface.

> **Architecture Diagram**

![System Architecture](docs/architecture_diagram.png)

---

# Explanation Sections

Every generated explanation includes the following information:

| Section                  | Description                                                      |
| ------------------------ | ---------------------------------------------------------------- |
| 📖 Description           | Explains the purpose of the command                              |
| 🧾 Syntax                | Shows the correct command syntax                                 |
| 🚩 Flag Analysis         | Explains supported flags (Local Knowledge Base only)             |
| 📊 Expected Output       | Describes the expected command output                            |
| ⚠️ Security Implications | Explains potential offensive or defensive security impact        |
| 🎯 MITRE ATT&CK Mapping  | Maps the command to relevant MITRE ATT&CK tactics and techniques |
| 🛡️ Defensive Guidance   | Provides defensive recommendations                               |
| ✅ Best Practices         | Lists recommended operational practices                          |

---

# Sample Commands

## Example 1 – Local Knowledge Base

**Input**

```bash
nmap -A scanme.nmap.org
```

**Explanation Source**

```
Local Knowledge Base
```

---

## Example 2 – Local Knowledge Base

**Input**

```bash
ssh user@192.168.1.10
```

**Explanation Source**

```
Local Knowledge Base
```

---

## Example 3 – Local Knowledge Base

**Input**

```bash
tcpdump -i eth0
```

**Explanation Source**

```
Local Knowledge Base
```

---

## Example 4 – AI Generated

**Input**

```bash
hydra -L users.txt
```

**Explanation Source**

```
Google Gemini AI
```

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/deepakbathula7/cybercodeedulabs-interns.git
```


---

## 2. Navigate to the Project

```bash
cd Command-Explainer
```

---

## 3. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Gemini API

Create a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Running the Application

Start the Streamlit application:

```bash
python -m streamlit run src/app.py
```

After launching, open:

```
http://localhost:8501
```

---

# Running Unit Tests

Execute all unit tests:

```bash
pytest
```

Expected output:

```text
=========================
9 tests passed
=========================
```

The project includes unit tests for:

- Validator
- Parser
- Knowledge Base
- Command Service

---

# Sample Commands

## Local Knowledge Base Examples

### Nmap

```bash
nmap -A scanme.nmap.org
```

Expected Source:

```
Local Knowledge Base
```

---

### SSH

```bash
ssh user@192.168.1.10
```

Expected Source:

```
Local Knowledge Base
```

---

### Tcpdump

```bash
tcpdump -i eth0
```

Expected Source:

```
Local Knowledge Base
```

---

### Netstat

```bash
netstat -tulnp
```

Expected Source:

```
Local Knowledge Base
```

---

## Gemini AI Example

```bash
hydra -L users.txt
```

Expected Source:

```
Gemini AI
```

---
# Design Decisions

The application follows a modular architecture to improve maintainability and scalability.

- **Validator** validates user input before processing.
- **Parser** extracts the command, flags, and targets.
- **Command Service** coordinates requests between the UI, local knowledge base, and Gemini AI.
- **Local Knowledge Base** provides fast responses for supported commands.
- **Gemini AI** acts as a fallback for unsupported commands.
- **Streamlit UI** provides an interactive interface for users.

This separation of responsibilities makes the application easier to extend and test.

---

# Future Enhancements

Potential improvements include:

- Support for additional cybersecurity tools
- Searchable command history
- Export explanations as PDF
- MITRE ATT&CK visualization
- Risk scoring for commands
- Offline AI model support
- Command bookmarking
- User authentication
- Dark and Light theme customization

---

# Acceptance Criteria

This project satisfies the requirements of **DF-105 – AI Cybersecurity Command Explainer**.

| Requirement | Status |
|------------|--------|
| Requirement Analysis | ✅ |
| Modular Architecture | ✅ |
| Python Implementation | ✅ |
| Streamlit UI | ✅ |
| Local Knowledge Base | ✅ |
| Gemini AI Integration | ✅ |
| AI Fallback | ✅ |
| Command Parsing | ✅ |
| Command Validation | ✅ |
| MITRE ATT&CK Mapping | ✅ |
| Defensive Guidance | ✅ |
| Documentation | ✅ |
| Unit Testing | ✅ |
| Architecture Diagram | ✅ |
| Sample Inputs/Outputs | ✅ |

---

# Project Deliverables

This repository includes:

- Complete source code
- Streamlit application
- Local cybersecurity knowledge base
- Google Gemini AI integration
- Unit tests
- Architecture diagram
- README documentation
- Screenshots
- Sample command inputs and outputs

---


# Author

**Deepak Bathula**

AI Cybersecurity Command Explainer