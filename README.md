# ⚡ Flaco AI - FREE Tier

**Local AI Coding Assistant - Powered by Ollama**

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/RouraIO/flaco.cli/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org)
[![Tier](https://img.shields.io/badge/tier-FREE-green.svg)](https://flaco.ai)

**100% Local. 100% Private. 100% Free Forever.**

---

## 🎯 What is Flaco?

Flaco is a **privacy-first AI coding assistant** that runs entirely on your local machine using Ollama. No cloud APIs, no data leaks, no subscriptions.

### Why Choose Flaco?

- **🔒 Complete Privacy**: All AI processing happens locally - your code never leaves your machine
- **💰 Zero Cost**: Free forever, no API fees or subscriptions
- **⚡ Fast**: Direct local connection, no network latency
- **🛠️ Powerful**: Full code understanding, file operations, git integration
- **🎨 Customizable**: Use any Ollama model, configure for your workflow
- **🔓 Open Source**: MIT licensed, transparent, community-driven

---

## 📦 FREE vs PREMIUM

This is the **FREE tier** of Flaco - perfect for individual developers and small projects.

| Feature | FREE Tier | PREMIUM Tier |
|---------|-----------|--------------|
| **Basic AI Assistant** | ✅ | ✅ |
| **Code Tools** (Read, Write, Edit, Glob, Grep) | ✅ | ✅ |
| **Context Loading** (FLACO.md) | ✅ | ✅ |
| **Model Management** | ✅ | ✅ |
| **Conversation History** | ✅ | ✅ |
| **Permissions System** | ✅ | ✅ |
| **Auto-update Notifications** | ✅ | ✅ |
| **Basic Code Review** | ✅ (10 files max) | ✅ Unlimited |
| **Specialized AI Agents** | ❌ | ✅ 10 agents |
| **Agent Swarms** | ❌ | ✅ Multi-agent collaboration |
| **Interactive Code Review** | ❌ | ✅ File selection |
| **Advanced Git Operations** | ❌ | ✅ Full workflow |
| **Project Management** | ❌ | ✅ |
| **Code Snippets Library** | ❌ | ✅ |
| **Todo Management** | ❌ | ✅ |
| **Quick Actions** | ❌ | ✅ |
| **Custom Agent Creation** | ❌ | ✅ |

**[→ Upgrade to PREMIUM](https://flaco.ai/premium)** for advanced features and team collaboration.

---

## 🚀 Quick Start

### Prerequisites

1. **Ollama** (required)
   ```bash
   # Install from https://ollama.ai

   # Pull recommended model
   ollama pull qwen2.5-coder:7b
   ```

2. **Python 3.9+** (required)
   ```bash
   python --version  # Check your version
   ```

### Installation

**Option 1: Install from PyPI (Coming Soon)**
```bash
pipx install flaco-ai
```

**Option 2: Install from GitHub**
```bash
# Using pipx (recommended)
pipx install git+https://github.com/RouraIO/flaco.cli.git

# Or using pip
pip install git+https://github.com/RouraIO/flaco.cli.git
```

**Option 3: Development Install**
```bash
git clone https://github.com/RouraIO/flaco.cli.git
cd flaco.cli
pipx install -e .
```

### First Run

```bash
flaco.cli
```

The setup wizard will guide you through:
1. Ollama URL configuration (default: http://localhost:11434)
2. Model selection (recommended: qwen2.5-coder:7b)
3. Theme customization
4. Permission mode setup

---

## 📖 Usage

### Interactive Mode

```bash
$ flaco.cli

  ███████╗██╗      █████╗  ██████╗ ██████╗
  ██╔════╝██║     ██╔══██╗██╔════╝██╔═══██╗
  █████╗  ██║     ███████║██║     ██║   ██║
  ██╔══╝  ██║     ██╔══██║██║     ██║   ██║
  ██║     ███████╗██║  ██║╚██████╗╚██████╔╝
  ╚═╝     ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝

⚡ Local AI Coding Assistant
   Powered by Ollama
   FREE TIER - Upgrade to Premium for advanced features

╭─────────────────────────── Session Info ───────────────────────────╮
│  📁 Working Dir:  /Users/you/projects/myapp                        │
│  📄 Context:      ✅ FLACO.md loaded                                │
│  🔗 Ollama:       ✅ Connected (http://localhost:11434)            │
│  🤖 Model:        qwen2.5-coder:7b                                 │
│  🔐 Permissions:  interactive                                      │
│  📦 Version:      v1.0.0 (FREE)                                    │
╰────────────────────────────────────────────────────────────────────╯

Type your message or '/' for commands

> You: Help me refactor this authentication function
```

### Basic Commands

```bash
/help                 # Show all available commands
/status               # Show current status
/model [name]         # Change Ollama model
/models               # List available models
/permissions [mode]   # Change permission mode (interactive/auto/headless)
/init                 # Create FLACO.md context file
/context              # Show current FLACO.md context
/history              # Show conversation history
/review               # Run basic code review (max 10 files)
/setup                # Run setup wizard again
/reset-config         # Reset configuration
/check-update         # Check for updates
/exit                 # Exit Flaco
```

### FLACO.md Context System

Create a `FLACO.md` file in your project root to provide persistent context:

```markdown
---
project: My Project
version: 1.0.0
---

# Project Guidelines

## Code Style
- Use TypeScript for all new code
- Follow ESLint configuration
- Prettier for formatting

## Architecture
- Clean architecture principles
- Dependency injection
- Small, focused functions

## Testing
- Jest testing framework
- >80% code coverage target
- Unit tests for business logic
```

Flaco will automatically load and follow these guidelines!

### Code Review

```bash
> /review

📂 Found 8 Python file(s) in current directory

Reviewing files (max 10 in FREE tier):
  ✓ agent.py (850 lines)
  ✓ cli.py (450 lines)
  ✓ ollama_client.py (200 lines)
  ...

📊 Code Review Results:
✅ Good: Clean code structure, good error handling
⚠️  Warning: Some functions could use more documentation
💡 Suggestion: Consider adding type hints to improve maintainability

[Upgrade to PREMIUM for unlimited interactive code review with file selection]
```

---

## ⚙️ Configuration

### User Configuration

Configuration is stored in `~/.flaco/config.json`:

```json
{
  "ollama_url": "http://localhost:11434",
  "ollama_model": "qwen2.5-coder:7b",
  "theme_color": "cyan",
  "permission_mode": "interactive",
  "setup_completed": true
}
```

Change settings anytime:
```bash
/setup              # Re-run setup wizard
/model llama3.1     # Change model
/permissions auto   # Change permissions
```

### Environment Variables

Create `.env` in your project (optional):

```bash
# Ollama Configuration
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=qwen2.5-coder:7b

# Permission Mode
FLACO_PERMISSION_MODE=interactive  # interactive|auto|headless
```

### Recommended Ollama Models

```bash
# Fast and capable (recommended)
ollama pull qwen2.5-coder:7b        # 4.7GB

# More powerful
ollama pull qwen2.5-coder:32b       # 18GB

# General purpose
ollama pull llama3.1:8b             # 4.7GB

# Multimodal support
ollama pull llama3.2-vision         # 7.9GB
```

---

## 🔐 Security & Privacy

### Privacy Guarantees

- **100% Local Processing**: All AI operations run on your local Ollama instance
- **No External APIs**: Zero network calls to cloud services
- **No Telemetry**: We don't track, collect, or transmit any data
- **Your Data Stays Yours**: Code never leaves your machine
- **GDPR/HIPAA Compliant**: By design, suitable for sensitive environments

### Security Features

**Command Validation**: Blocks dangerous patterns
- Recursive deletions (`rm -rf /`)
- Disk operations (`dd`, `mkfs`)
- Fork bombs
- Piped downloads (`curl | bash`)
- Overly permissive operations

**File Protection**: Protected paths
- System directories (`/etc`, `/bin`, `/sbin`, `/boot`)
- Sensitive files (SSH keys, sudo config, credentials)
- User secrets (`.env`, `secrets.json`)

**Output Sanitization**: Automatically redacts secrets
- Passwords, API keys, tokens
- AWS credentials
- SSH private keys
- Database connection strings
- JWT tokens

### Permission Modes

**Interactive** (default): Asks before destructive operations
```bash
⚠️  Permission required: bash
Command: rm old_backup.tar.gz
Allow? [y/N]:
```

**Auto-approve**: Auto-approves all operations (use carefully)
```bash
flaco.cli --permissions auto
```

**Headless**: Denies operations requiring permission (for CI/CD)
```bash
flaco.cli --permissions headless
```

---

## 🛠️ What FREE Tier Includes

### Core Features

✅ **AI-Powered Coding Assistant**
- Code generation, explanation, refactoring
- Bug fixing and debugging
- Code optimization suggestions
- Architecture and design advice

✅ **File Operations**
- Read files with syntax highlighting
- Write new files
- Edit existing files with precision
- Search codebase with glob patterns
- Grep for specific code patterns

✅ **Context Management**
- Load project context from FLACO.md
- Persistent guidelines across sessions
- Project-specific configurations

✅ **Basic Code Review**
- Review up to 10 files at once
- Quality analysis
- Security checks
- Best practices suggestions

✅ **Model Management**
- Use any Ollama model
- Switch models on the fly
- List and compare available models

✅ **Conversation History**
- View past conversations
- Context retention across session
- Clear history when needed

✅ **Auto-updates**
- Automatic update notifications
- Easy upgrade process
- Stay current with latest features

---

## 🌟 Upgrade to PREMIUM

Want more power? **Flaco PREMIUM** unlocks advanced features:

### 10 Specialized AI Agents
- **Networking Expert** (Tim) - DNS, CDN, networking
- **Database Architect** (Craig) - SQL, NoSQL, optimization
- **Frontend Master** (Jony) - React, Vue, design systems
- **Hardware Engineer** (Phil) - Performance, hardware integration
- **Marketing Strategist** (Katie) - Growth, analytics, SEO
- **DevOps Lead** (Jeff) - AWS, CI/CD, infrastructure
- **Security Expert** (Bob) - Security, compliance, audits
- **Product Manager** (Lisa) - Strategy, roadmap, features
- **Service Architect** (Eddie) - Microservices, APIs, cloud

### Agent Swarms
- Multi-agent collaboration on complex tasks
- Automatic task decomposition
- Parallel execution for faster results

### Interactive Code Review
- Select exactly which files to review
- Review in manageable batches
- Track progress across sessions
- No file limits

### Advanced Features
- Full git workflow integration (`/git`)
- Project management (`/project`)
- Code snippets library (`/snippet`)
- Todo management (`/todos`)
- Quick actions (`#commands`)
- Custom agent creation
- Contribution statistics (`/stats`)
- Activity recaps (`/recap`)

**[→ Learn more about PREMIUM](https://flaco.ai/premium)**

Installation:
```bash
pipx install flaco-ai-premium

# Run with
flaco-premium
# or
flacopro
```

---

## 📚 Documentation

- **[Quick Start Guide](docs/QUICKSTART.md)** - Get started in 5 minutes
- **[Mac Installation Guide](docs/install/MAC.md)** - macOS setup
- **[Linux Installation Guide](docs/install/LINUX.md)** - Linux setup
- **[Windows Installation Guide](docs/install/WINDOWS.md)** - Windows/WSL setup
- **[Feature Comparison](FEATURE_COMPARISON.md)** - FREE vs PREMIUM
- **[Changelog](CHANGELOG.md)** - Release notes

---

## 🐛 Troubleshooting

### Cannot connect to Ollama

```bash
# 1. Check if Ollama is running
curl http://localhost:11434/api/tags

# 2. Start Ollama if needed
ollama serve

# 3. Verify URL in config
cat ~/.flaco/config.json
```

### Model not found

```bash
# List installed models
ollama list

# Pull recommended model
ollama pull qwen2.5-coder:7b
```

### Slow performance

```bash
# Use smaller/faster model
> /model qwen2.5-coder:7b

# Check system resources
htop
```

---

## 🤝 Contributing

We welcome contributions!

```bash
# Fork and clone
git clone https://github.com/YOUR-USERNAME/flaco.cli.git
cd flaco.cli

# Create feature branch
git checkout -b feature/amazing-feature

# Install in dev mode
pip install -e .

# Make changes and test
pytest

# Commit and push
git commit -m "Add amazing feature"
git push origin feature/amazing-feature

# Open Pull Request
```

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/RouraIO/flaco.cli/issues)
- **Discussions**: [GitHub Discussions](https://github.com/RouraIO/flaco.cli/discussions)
- **Website**: [https://flaco.ai](https://flaco.ai)

---

## 🙏 Acknowledgments

- Powered by [Ollama](https://ollama.ai)
- Built with [Rich](https://rich.readthedocs.io/) for terminal UI
- Inspired by modern AI coding assistants

---

**Made with ⚡ by [Roura.io](https://roura.io)**

*Flaco v1.0.0 FREE - Your privacy-first AI coding companion*
