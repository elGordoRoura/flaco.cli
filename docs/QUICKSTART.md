# ⚡ Flaco AI - 5 Minute Quick Start

Get started with Flaco AI in 5 minutes or less!

---

## Prerequisites Checklist

Before starting, make sure you have:

- [ ] **macOS 10.15+**, **Linux**, or **Windows 10/11** with WSL2
- [ ] **Python 3.9 or later** (`python3 --version`)
- [ ] **10+ GB free disk space** (for Ollama model)
- [ ] **8+ GB RAM** (16GB recommended)

---

## Step 1: Install Ollama (2 minutes)

### macOS

```bash
# Download from https://ollama.ai and drag to Applications
# OR use Homebrew:
brew install ollama
```

### Linux

```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Windows

```bash
# First install WSL2 (if not already):
wsl --install

# Then in Ubuntu terminal:
curl -fsSL https://ollama.ai/install.sh | sh
```

### Pull a Model

```bash
# Pull recommended model (4.7GB - takes 2-5 minutes depending on connection)
ollama pull qwen2.5-coder:7b

# Verify it's running
curl http://localhost:11434/api/tags
```

---

## Step 2: Install Flaco AI (1 minute)

### Install pipx (if not installed)

**macOS:**
```bash
brew install pipx
pipx ensurepath
```

**Linux:**
```bash
sudo apt install pipx  # Ubuntu/Debian
sudo dnf install pipx  # Fedora
pipx ensurepath
```

**Windows (WSL):**
```bash
sudo apt install pipx
pipx ensurepath
```

Close and reopen your terminal after running `pipx ensurepath`.

### Install Flaco AI

```bash
# From PyPI (coming soon)
pipx install flaco-ai

# OR from GitHub (current)
pipx install git+https://github.com/RouraIO/flaco.cli.git
```

---

## Step 3: First Run (2 minutes)

Launch Flaco:

```bash
flaco.cli
```

You'll see a setup wizard:

```
👋 Welcome to Flaco!

? Ollama URL: [http://localhost:11434]
→ Press Enter to accept default

? Model: [qwen2.5-coder:7b]
→ Press Enter to select

? Theme color:
  cyan
  green
  blue
  magenta
→ Choose your preference

? Permission mode:
  interactive  (asks before operations)
  auto         (auto-approves all)
  headless     (denies all operations)
→ Choose "interactive" (recommended)

✅ Setup complete! Happy coding!
```

---

## Step 4: Try It Out!

### Basic Chat

```bash
> You: Explain what a Python decorator is

[Flaco AI provides explanation...]
```

### File Operations

```bash
> You: Read the README.md file

[Flaco reads and displays README.md]

> You: Create a function that calculates fibonacci numbers

[Flaco generates code]

> You: Save that to fibonacci.py

[Flaco saves the file]
```

### Code Review

```bash
> /review

[Flaco reviews up to 10 Python files in current directory]
```

### Get Help

```bash
> /help

[Shows all available commands]
```

---

## Common Commands

```bash
/help              # Show all commands
/status            # Current status
/model [name]      # Change model
/models            # List available models
/init              # Create FLACO.md context file
/context           # Show FLACO.md
/review            # Code review (max 10 files in FREE)
/permissions [mode] # Change permission mode
/exit              # Exit Flaco
```

---

## Quick Tips

### 1. Create Project Context

Initialize FLACO.md in your project:

```bash
> /init
```

Edit the generated `FLACO.md` to add:
- Project guidelines
- Code style preferences
- Architecture notes
- Testing requirements

Flaco will automatically follow these guidelines!

### 2. Use Different Models

```bash
# List available models
> /models

# Switch to different model
> /model llama3.1:8b

# Pull new model
ollama pull codellama:13b
```

### 3. Change Permission Mode

```bash
# Auto-approve all (use carefully!)
> /permissions auto

# Back to interactive
> /permissions interactive
```

---

## Troubleshooting

### "Cannot connect to Ollama"

```bash
# Start Ollama
ollama serve &

# Or on Mac, launch Ollama app from Applications
```

### "command not found: flaco.cli"

```bash
# Re-run pipx ensurepath
pipx ensurepath

# Close and reopen terminal
# OR manually add to PATH:
export PATH="$HOME/.local/bin:$PATH"
```

### "Model not found"

```bash
# Pull the model
ollama pull qwen2.5-coder:7b

# List installed models
ollama list
```

---

## Next Steps

Now that you're up and running:

1. **Read the full README**: [README.md](../README.md)
2. **Try Code Review**: Navigate to your project and run `/review`
3. **Create FLACO.md**: Add project-specific context with `/init`
4. **Explore Commands**: Type `/help` to see everything
5. **OS-Specific Guides**:
   - [Mac Installation](install/MAC.md)
   - [Linux Installation](install/LINUX.md)
   - [Windows Installation](install/WINDOWS.md)

---

## Upgrade to PREMIUM

Want more power?

**PREMIUM includes:**
- 🤖 10 specialized AI agents
- 🔀 Agent swarms (multi-agent collaboration)
- 🔍 Interactive code review (unlimited files)
- 📋 Code snippets library (20+)
- ⚡ Advanced git operations
- 📁 Project management
- ✅ Todo tracking
- 📊 Contribution stats

Learn more: [https://flaco.ai/premium](https://flaco.ai/premium)

Installation:
```bash
pipx install flaco-ai-premium
flaco-premium  # or flacopro
```

---

## Get Help

- **GitHub Issues**: [https://github.com/RouraIO/flaco.cli/issues](https://github.com/RouraIO/flaco.cli/issues)
- **Discussions**: [https://github.com/RouraIO/flaco.cli/discussions](https://github.com/RouraIO/flaco.cli/discussions)

---

**Happy coding with Flaco AI!** ⚡

*Made by [Roura.io](https://roura.io)*
