# 🤖 MR Review Accelerator

**A multi-agent AI code review system built on GitLab's Duo Agent Platform that automatically reviews merge requests for code quality, security vulnerabilities, and bugs.**

Built for the [GitLab AI Hackathon 2026](https://gitlab-ai-hackathon-2026.devpost.com/).

---

## 🎯 What It Does

MR Review Accelerator automates the code review process by orchestrating **4 specialized AI agents** in a sequential pipeline. When triggered on a merge request, it analyzes the code changes and posts a structured review comment — all within seconds.

**Before:** Developers manually read diffs, check for bugs, review code style, and look for security issues. This takes 10–15 minutes per MR and is prone to human oversight.

**After:** Mention the service account on any MR and get an automated, comprehensive review in under 60 seconds.

---

## 🏗️ Architecture

The flow chains 4 agents in sequence, each with a specialized role:

```
┌─────────────────┐     ┌──────────────────────┐     ┌──────────────────────┐     ┌──────────────────┐
│  Diff Analyzer   │────▶│  Code Quality        │────▶│  Bug & Security      │────▶│  Summary Reporter │
│                  │     │  Reviewer             │     │  Detector            │     │                  │
│  Reads MR diff   │     │  Checks naming,      │     │  Finds bugs,         │     │  Combines all     │
│  and summarizes  │     │  complexity,          │     │  hardcoded secrets,  │     │  findings and     │
│  all changes     │     │  readability          │     │  injection risks     │     │  posts comment    │
└─────────────────┘     └──────────────────────┘     └──────────────────────┘     └──────────────────┘
```

### Agent Details

| Agent | Role | Tools Used |
|-------|------|------------|
| **Diff Analyzer** | Reads the MR diff and metadata, produces a structured summary of all changes | `list_merge_request_diffs`, `get_merge_request` |
| **Code Quality Reviewer** | Reviews changed files for naming conventions, complexity, duplication, and readability | `get_repository_file`, `read_file`, `gitlab_blob_search` |
| **Bug & Security Detector** | Scans for bugs, missing error handling, hardcoded secrets, SQL injection, XSS, and other vulnerabilities | `get_repository_file`, `read_file`, `gitlab_blob_search` |
| **Summary Reporter** | Combines findings from all agents into a formatted review and posts it as an MR comment | `create_merge_request_note` |

---

## 🚀 How to Use

### Prerequisites

- A GitLab project within a group that has GitLab Duo enabled
- At least Developer role in the project

### Triggering a Review

1. Open any merge request in the project
2. Write a comment mentioning the service account:
   ```
   @ai-mr-review-accelerator-gitlab-ai-hackathon review this merge request
   ```
3. The flow triggers automatically and runs in CI/CD
4. Monitor progress in **Automate → Sessions**
5. The AI review comment appears on the MR when complete

### What the Review Looks Like

The bot posts a structured comment on the MR:

```markdown
## 🤖 AI Code Review

### 📋 Code Quality
- [specific findings with file names and line numbers]

### 🔒 Bugs and Security
- [findings flagged as Critical / Warning / Info]

### 📊 Verdict
[Looks good to merge ✅ / Requesting changes ⚠️ / Needs discussion 💬]

---
Reviewed by MR Review Accelerator — a multi-agent AI code review flow
```

---

## 📁 Project Structure

```
├── flows/
│   └── flow.yml              # Main flow definition with 4 agents
├── agents/
│   ├── diff-reader.yml       # Standalone diff analyzer agent
│   ├── code-quality-reviewer.yml  # Standalone code quality agent
│   ├── bug-security-detector.yml  # Standalone security scanner agent
│   └── summary-reporter.yml  # Standalone summary writer agent
├── test-code/
│   └── bad-example.py        # Intentionally messy code for testing
├── LICENSE
└── README.md
```

---

## 🧪 Testing

The `test-code/bad-example.py` file contains intentionally problematic code for testing the review flow, including:

- Hardcoded database passwords and API keys
- SQL injection vulnerabilities via string concatenation
- Poor naming conventions (`x`, `d`, `tmp`)
- Missing error handling
- Overly complex functions
- No input validation

Create a branch with this file, open an MR, and trigger the flow to see the agents identify all these issues.

---

## 🛠️ Tech Stack

- **GitLab Duo Agent Platform** — Agent orchestration and execution
- **YAML** — Flow and agent configuration
- **GitLab CI/CD** — Flow execution runtime
- **GitLab API Tools** — `list_merge_request_diffs`, `get_merge_request`, `get_repository_file`, `read_file`, `gitlab_blob_search`, `create_merge_request_note`

---

## 🎥 Demo

[Watch the demo video →](https://youtu.be/4ji_DlIlVvI)

---

## 💡 Key Design Decisions

**Why 4 separate agents instead of 1?**
Each agent has a focused role with specific tools, leading to more thorough and specialized analysis. The diff analyzer provides context for downstream agents, the quality and security reviewers work independently on their domains, and the summary reporter ensures a clean, unified output.

**Why sequential pipeline?**
The code quality reviewer and bug detector both need the diff summary to know which files to examine. The summary reporter needs all findings before posting. This sequential design ensures each agent has the context it needs.

**Why post as a comment?**
MR comments are the natural place for code review feedback in GitLab. Developers can reply, discuss, and resolve findings inline — just like a human review.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Emanuel Ungureanu** — [@0xemiungureanu](https://gitlab.com/gitlab-ai-hackathon/participants/34699051)

Computer Science student at the University of Craiova, Romania.
Built for the GitLab AI Hackathon 2026.
