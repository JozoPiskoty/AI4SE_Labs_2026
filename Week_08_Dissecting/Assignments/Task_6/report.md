
# Task 6 – Subagents

## 1. Initial prompt

I asked GitHub Copilot to use a subagent to review the configuration files in my repository. The goal was to explain the purpose of each file and check whether their instructions were consistent.

## 2. Subagent task

The main agent delegated the following task:

"Read only these four files in the current repository: AGENTS.md, .github/copilot-instructions.md, .github/agents/dissecting-tutor.agent.md, and .github/skills/assignment-checker/SKILL.md. Briefly explain the purpose of each, then assess whether their instructions are consistent with one another, citing specific guidance or examples from the files. Do not modify any files and do not delegate further. Stop after reporting findings."

## 3. Subagent results

The subagent identified the following purposes:

- **AGENTS.md:** Provides general instructions for working with the repository, including rules for deliverables and file changes.
- **copilot-instructions.md:** Contains repository-specific instructions for GitHub Copilot.
- **dissecting-tutor.agent.md:** Defines a study assistant that helps with assignments and avoids modifying files without permission.
- **SKILL.md:** Defines a workflow for reviewing assignments and checking whether they are ready for submission.

The subagent also checked whether the instructions were consistent. It found that all files encourage reading the relevant requirements, preserving the repository structure and avoiding unnecessary changes.

No major conflicts were found, and no files were modified.

## 4. Conclusion

GitHub Copilot successfully delegated the review to a subagent and returned its findings to the main conversation. This showed how subagents can handle smaller tasks independently while the main agent collects and summarizes their results.
