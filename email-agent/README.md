# Email Declutterer Pro - Complete Inbox Management System

Tired of spending hours sorting through a cluttered inbox? Email Declutterer Pro is a powerful AI-powered system that automates your email management, saving you time and boosting your productivity. This project, built with the `crewAI` framework, uses a team of specialized AI agents that work together to analyze, organize, and streamline your inbox.

## How It Works: The Agent Workflow

The system operates through a sequential workflow where each agent performs a specific task and passes the results to the next. This ensures a comprehensive and efficient email management process.

Here's a visual representation of the workflow:

```mermaid
graph TD
    A[1. Email Inbox Analysis] --> B[2. Spam & Promotional Filtering];
    B --> C[3. Priority Inbox Organization];
    C --> D[4. Thread Management Organization];
    D --> E[5. Smart Response Generation];
    E --> F[6. Email Analytics & Performance Report];
```


## The Power of a Specialized Crew

Our system is composed of a crew of AI agents, each with a unique role:

- **Email Analysis & Classification Specialist:** The first line of defense. This agent reads and classifies every email, identifying its type (spam, promotional, personal, business), urgency, and whether it's from a VIP.
- **Spam & Promotional Filter Manager:** The gatekeeper. This agent takes the classified emails and creates rules to filter out spam and unwanted promotional content.
- **Priority & VIP Management Specialist:** The organizer. This agent creates a priority inbox, highlighting messages from VIPs and those that are time-sensitive.
- **Thread & Organization Manager:** The archivist. This agent cleans up your inbox by archiving completed conversations and summarizing long email threads.
- **Smart Response Generator:** The time-saver. This agent drafts intelligent responses to routine emails, so you don't have to.
- **Email Analytics & Optimization Expert:** The analyst. This agent provides a report on your email habits, showing you how much time you've saved and offering tips for further improvement.

## Getting Started

### Installation

Ensure you have Python >=3.10 <3.14 installed. This project uses [UV](https://docs.astral.sh/uv/) for dependency management.

1.  **Install uv:**
    ```bash
    pip install uv
    ```
2.  **Install dependencies:**
    ```bash
    crewai install
    ```

### Customizing

1.  **Add your `OPENAI_API_KEY` to the `.env` file.**
2.  Modify agent and task configurations in `src/email_declutterer_pro___complete_inbox_management_system/config/`.
3.  Add your own logic and tools in `src/email_declutterer_pro___complete_inbox_management_system/crew.py`.
4.  Customize inputs in `src/email_declutterer_pro___complete_inbox_management_system/main.py`.

### Running the Project

To start the email management crew, run the following command from the project's root folder:

```bash
crewai run
```

This will kick off the workflow, and the agents will begin organizing your inbox. The final output will be a `report.md` file with a summary of the actions taken and analytics on your email usage.

## Support

For support, questions, or feedback:

- Visit our [documentation](https://docs.crewai.com)
- Reach out on [GitHub](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)