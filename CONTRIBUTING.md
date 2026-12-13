# Contributing to Koel

## Getting Started

### Prerequisites

- Python 3.12+
- Flutter 3.50.3+
- Docker & Docker Compose
- Git

### Setup

```bash
git clone https://github.com/your-org/koel.git
cd koel
cp .env.example .env
# Configure your .env file with proper secrets
docker-compose up -d redis kafka zookeeper
chmod +x generate-ssl.sh && ./generate-ssl.sh
```

## Development Workflow

1. Create a feature branch: `git checkout -b feat/your-feature`
2. Make changes to the codebase
3. Run tests and smoke tests
4. Commit with descriptive message
5. Push and create PR

### Code Style

- Use 4-space indentation for Python
- Follow Flutter guidelines (dart_style)
- Keep files under 150 lines where possible
- Use DRY principles with reusable widgets/mixins

## Branch Naming Convention

- `feat/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `chore/` - Maintenance tasks
