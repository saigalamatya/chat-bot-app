# Chatbot Application with Multiple Models

This application allows you to interact with different chatbot models. You can either use the **API via `InferenceClient`** or log in to **Hugging Face** to access models.

---

## Prerequisites

- Python 3.8 or higher
- `pip` package manager

---

## Setup

### 1. Create a Python Virtual Environment

```bash
python -m venv venv
```

### 2. Activate the Virtual Environment

* On Linux/macOS:
```bash
source venv/bin/activate
```

* On Windows (Command Prompt):
```cmd
venv\Scripts\activate
```

* On Windows (PowerShell):
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

## Hugging Face Authentication (Optional)

You can access models using a Hugging Face account and API token.
1. Create a Hugging Face account and generate an API token.
   Refer to this guide: Hugging Face Token Setup
2. Login using the Hugging Face CLI:

```bash
hf auth login
```

3. Enter your API key when prompted.

## Usage

After authentication, you can use the models in your chatbot application. You can choose to:
- Use the InferenceClient API, or
- Use your Hugging Face account to load models directly.