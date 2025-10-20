# Product Requirements Document: Gemini CLI Agent

## 1. Overview

The Gemini CLI Agent is a command-line application designed to fetch and interact with Gmail emails. It provides a seamless way to retrieve emails with a specific label and ask questions about their content.

## 2. Components

The system is composed of two main components:

### 2.1. MCP Server

-   **Functionality:** The MCP Server is responsible for fetching emails from a Gmail account.
-   **Trigger:** It specifically looks for emails labeled with `MCP_mail`.
-   **Storage:** Fetched emails will be saved locally in a directory named `saved_mails`.

### 2.2. Gemini CLI Command

-   **Functionality:** The agent's functionality is now exposed as a Gemini CLI command (`gmail_mcp`) defined in `.gemini/commands/gmail_mcp.toml`.
-   **Interaction:** Users can interact with fetched emails and ask questions about their content directly via the CLI command.

## 3. Development Environment

-   **Virtual Environment:** This project will use `uv` for managing the Python virtual environment. `uv` should be used to create, activate, and manage project dependencies.