# Graphite AI - Quick Reference Card

## 🚀 Quick Start

```bash
# Install (macOS)
brew install withgraphite/tap/graphite

# Initialize in your repo
gt repo init
```

## 📋 Essential Commands

### Branch Operations
```bash
gt branch create <name>              # Create new branch
gt branch list                      # List all branches
gt checkout <name>                  # Switch branch
gt branch delete <name>             # Delete branch
```

### Stack Operations (Graphite's Power Feature)
```bash
gt branch create <name> --onto <parent>  # Create stacked branch
gt stack sync                            # Sync all branches in stack
gt stack restack                         # Rebase stack onto main
gt stack submit                          # Submit all as PRs
gt log short                             # Visualize stack
```

### Commits & PRs
```bash
gt commit -m "message"              # Commit changes
gt commit --amend                    # Amend last commit
gt pr create                         # Create PR interactively
gt pr list                           # List PRs
```

### Status & Sync
```bash
gt status                            # Check current status
gt sync                              # Sync with remote
gt push                              # Push current branch
gt web                               # Open Graphite UI
```

## 🎯 Common Workflows

### Workflow 1: Single Feature Branch
```bash
gt branch create feature/my-feature
# ... make changes ...
gt commit -m "Add feature"
gt push
gt pr create
```

### Workflow 2: Stacked Branches
```bash
# Create base branch
gt branch create feature/base
# ... make changes ...
gt commit -m "Base changes"

# Create dependent branch
gt branch create feature/dependent --onto feature/base
# ... make changes ...
gt commit -m "Dependent changes"

# View and submit
gt log short
gt stack submit
```

### Workflow 3: Sync & Update
```bash
gt sync                              # Fetch latest
gt stack restack                     # Rebase onto updated main
gt stack sync                        # Sync all branches
```

## 🌐 UI Access

```bash
gt web                               # Opens Graphite dashboard
```

The UI shows:
- Visual branch stack
- PR status and dependencies
- Code review interface
- Merge readiness

## 💡 Pro Tips

1. Use `gt log short` frequently to visualize your stack
2. Run `gt sync` before creating new branches
3. Use `gt stack submit` to create all PRs at once
4. The UI (`gt web`) is great for complex stacks
5. Keep branch names descriptive and consistent

## 📚 Need Help?

```bash
gt --help                           # General help
gt <command> --help                 # Command-specific help
```

Full guide: See `GRAPHITE_GUIDE.md`
