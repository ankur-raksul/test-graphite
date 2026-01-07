# Graphite AI - Command Line and UI Guide

## What is Graphite?

Graphite is a powerful tool for managing Git branches and pull requests, making it easier to work with stacked branches and maintain a clean Git history.

## Installation

### macOS
```bash
brew install withgraphite/tap/graphite
```

### Other Platforms
Visit [https://graphite.dev/docs](https://graphite.dev/docs) for installation instructions.

## Basic Terminal Commands

### Initialization
```bash
# Initialize Graphite in your repository
gt repo init
```

### Branch Management

#### Create a new branch
```bash
gt branch create <branch-name>
# Example:
gt branch create feature/add-login
```

#### List branches
```bash
gt branch list
```

#### Switch branches
```bash
gt branch checkout <branch-name>
# Or use the short alias:
gt checkout <branch-name>
```

#### Delete a branch
```bash
gt branch delete <branch-name>
```

### Stack Management (Graphite's Key Feature)

#### Create a stack of branches
```bash
# Create a branch that stacks on top of another
gt branch create <branch-name> --onto <parent-branch>
```

#### View the stack
```bash
gt log short
# Shows your branch stack visually
```

#### Sync the stack
```bash
# Update all branches in your stack
gt stack sync
```

#### Restack branches
```bash
# Rebase your stack onto the latest main/master
gt stack restack
```

### Commits

#### Create a commit
```bash
gt commit -m "Your commit message"
# Or use the interactive mode:
gt commit
```

#### Amend the last commit
```bash
gt commit --amend
```

### Pull Requests

#### Create a PR
```bash
gt pr create
# Opens interactive PR creation
```

#### List PRs
```bash
gt pr list
```

#### Submit PRs
```bash
# Submit all branches in your stack as PRs
gt stack submit
```

### Status and Information

#### Check status
```bash
gt status
# Shows current branch and stack status
```

#### View logs
```bash
gt log short    # Short format
gt log long     # Detailed format
```

### Syncing with Remote

#### Sync with remote
```bash
gt sync
# Fetches and syncs with remote repository
```

#### Push changes
```bash
gt push
# Pushes current branch and updates PR if it exists
```

## Graphite UI

### Accessing the UI

1. **Web Dashboard**: After running Graphite commands, you'll often see a URL in the output that takes you to the Graphite dashboard.

2. **Open Dashboard Directly**:
```bash
gt web
# Opens the Graphite web UI in your browser
```

### UI Features

The Graphite UI provides:

1. **Visual Stack View**: See all your branches in a visual stack format
2. **PR Management**: Create, view, and manage pull requests
3. **Code Review**: Review code changes across your stack
4. **Branch Visualization**: Understand the relationship between branches
5. **Merge Status**: See which branches are ready to merge

### Common UI Workflows

1. **View Your Stack**:
   - Open `gt web` or visit the dashboard URL
   - See all branches in your stack visually
   - Click on any branch to see its details

2. **Create PRs**:
   - Use the UI to create PRs for branches in your stack
   - The UI shows dependencies between PRs

3. **Review Changes**:
   - View diffs for each branch
   - See how changes stack on top of each other

## Example Workflow

Here's a typical workflow using Graphite:

```bash
# 1. Start from main branch
gt checkout main
gt sync

# 2. Create your first feature branch
gt branch create feature/add-authentication

# 3. Make changes and commit
# ... edit files ...
gt commit -m "Add authentication module"

# 4. Create a dependent branch (stacks on top)
gt branch create feature/add-login --onto feature/add-authentication

# 5. Make more changes
# ... edit files ...
gt commit -m "Add login functionality"

# 6. View your stack
gt log short

# 7. Sync and restack if needed
gt stack sync
gt stack restack

# 8. Submit all branches as PRs
gt stack submit

# 9. View in UI
gt web
```

## Tips and Best Practices

1. **Keep stacks small**: Don't create too many dependent branches
2. **Sync regularly**: Run `gt sync` to stay up to date with remote
3. **Use descriptive branch names**: Make it clear what each branch does
4. **Review your stack**: Use `gt log short` to visualize before submitting
5. **Leverage the UI**: The web UI is great for understanding complex stacks

## Getting Help

```bash
# Get help for any command
gt --help
gt <command> --help

# Example:
gt branch --help
gt stack --help
```

## Resources

- Official Documentation: [https://graphite.dev/docs](https://graphite.dev/docs)
- GitHub: [https://github.com/withgraphite/graphite-cli](https://github.com/withgraphite/graphite-cli)
