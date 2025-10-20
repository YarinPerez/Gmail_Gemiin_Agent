# Gemini CLI Agent

A command-line interface (CLI) tool designed to fetch and interact with Gmail emails. This tool consists of two main components: an MCP Server for fetching and saving emails, and an Agent for querying the saved emails.

## Features

-   **Gmail Integration**: Authenticate with Gmail API to fetch emails.
-   **Email Fetching**: Retrieve emails based on specific labels (e.g., `MCP_mail`).
-   **Email Saving**: Save fetched emails locally in a structured format (JSON).
-   **CLI Agent**: Interact with saved emails by asking questions.

## Getting Started

### Prerequisites

-   Python 3.8+
-   `uv` (a fast Python package installer and resolver)

### 1. Setup Development Environment

First, ensure you have `uv` installed. If not, you can install it using `pip`:
```bash
pip install uv
```

Navigate to the project root directory and create a virtual environment:
```bash
uv venv
```

Activate the virtual environment:
-   **Windows**:
    ```bash
    .venv\Scripts\activate
    ```
-   **macOS/Linux**:
    ```bash
    source .venv/bin/activate
    ```

Install the required Python packages:
```bash
uv pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib click
```

### 2. Configure Gmail API Access

To fetch emails, you need to enable the Gmail API and obtain `credentials.json` from the Google Cloud Console.

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a new project or select an existing one.
3.  Navigate to "APIs & Services" > "Enabled APIs & services".
4.  Search for and enable "Gmail API".
5.  Go to "APIs & Services" > "Credentials".
6.  Click "CREATE CREDENTIALS" > "OAuth client ID".
7.  Select "Desktop app" as the application type and give it a name.
8.  Click "CREATE" and then "DOWNLOAD JSON" to download your `credentials.json` file.
9.  Place this `credentials.json` file in the **root directory** of this project.

The first time you run the MCP Server to fetch emails, a browser window will open asking you to authorize access to your Gmail account. After authorization, a `token.json` file will be created to store your credentials for future use.

## Usage

### MCP Server: Fetching and Saving Emails

To fetch emails with the `MCP_mail` label and save them to the `saved_mails` directory:

```bash
python -m mcpserver/email_fetcher.py
```
This script will:
1.  Authenticate with your Gmail account (first time setup requires browser interaction).
2.  Fetch emails labeled `MCP_mail`.
3.  Parse their content (subject, sender, body).
4.  Save each email as a JSON file in the `saved_mails` directory.

### Gemini CLI Command: Querying Saved Emails

To ask questions about the emails saved in the `saved_mails` directory using the Gemini CLI:

```bash
gemini gmail_mcp query "your question here"
```

or
```bash
gemini 
/gmail_mcp
"your question here"
```
Example:
```bash
gemini gmail_mcp query "meeting"
```
This will search for the keyword "meeting" in the subject, sender, and body of all saved emails and display relevant results.

## Example Interaction

After fetching emails using the MCP Server, you can interact with them through the Gemini CLI. Assuming you have saved emails in the `saved_mails` directory (e.g., `199fd38b76c7ef3c.json`, `199fd391635a4458.json`, `199fd3993fce6b22.json`). here is an example from docs/agent_chat.json:

```
user: gemini gmail_mcp query "how many emails are there"
```
```
model: There are 3 emails.
```
```
user: gemini gmail_mcp query "can you give me a summary of those emails?"
```
```
model: Here's a summary of the emails:

All three emails are from "ExplosiveBrain <yarinsfog@gmail.com>" and share a similar core message: "Dear [Recipient Name], This is a sample text for an email. Best regards, ExplosiveBrain".

*   **Email 1 (Subject: MCP 1):** Contains only the core message.
*   **Email 2 (Subject: MCP 2):** Contains the core message followed by some additional seemingly random text: "asddassadasdsadasda" and "asdasdsadasdsad".
*   **Email 3 (Subject: MCP 3):** Contains some initial random characters ("jkljkljkl..."), followed by the core message, and then more random characters ("kl;k;lk;k;l").
```
```
user: gemini gmail_mcp query "who sent these emails"
```
```
model: All of these emails were sent by ExplosiveBrain <yarinsfog@gmail.com>.
```
```
user: gemini gmail_mcp query "what is the label of those emails?"
```
```
model: The label of those emails is 'MCP_mail'.
```

## Testing

To run the unit tests for both the MCP Server and Agent components:

```bash
python -m unittest discover tests
```

## Project Structure

```
.
├── .gemini/
│   └── commands/
│       └── gmail_mcp.toml
├── docs/
│   ├── prd.md
│   └── tasks.json
├── mcpserver/
│   ├── __init__.py
│   ├── email_fetcher.py
│   └── gmail_auth.py
├── saved_mails/ (created after fetching emails)
├── tests/
│   ├── test_agent.py
│   └── test_mcpserver.py
├── .venv/ (Python virtual environment)
├── credentials.json (Your Gmail API credentials - **DO NOT COMMIT**)
├── token.json (Automatically generated after first authentication - **DO NOT COMMIT**)
└── README.md
```
