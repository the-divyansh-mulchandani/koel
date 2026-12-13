# Koel - Twitter/X Clone

A minimal, modular, and extendable full-stack micro-blogging platform built with Django (Python) and Flutter.

## Architecture

- **Backend**: Django MVC architecture with 4 apps (`core`, `accounts`, `social`, `agents`)
- **Frontend**: Flutter Web/Mobile application
- **AI Backend**: Ollama for agent-powered features
- **Infrastructure**: Redis, Apache Kafka, Docker Compose

## Features

### Authentication & Security
- JWT OAuth with access and refresh tokens
- Role-based authorization (User, Moderator, Admin)
- Brute-force protection (5 failed attempts lockout)
- OTP verification with SMTP fallback (`012345`)
- Helmet-equivalent security headers

### Social Features
- Posts, threads/replies, likes, reposts, bookmarks
- User profiles and follow system
- Notifications
- Admin dashboard for moderation

### Agents (Ollama-Powered)
- Postman: Voice/Chat Customer Support Agent
- Mail Guard: Spam & Flooding Inspector

## Getting Started

```bash
# Clone repository
git clone https://github.com/your-org/koel.git
cd koel

# Setup environment
cp .env.example .env

# Start infrastructure services
docker-compose up -d redis kafka zookeeper

# Generate SSL certificates
chmod +x generate-ssl.sh && ./generate-ssl.sh

# Run backend tests
python manage.py test

# Build and run Flutter app
flutter pub get
flutter run -d chrome
```

## Project Structure

```
koel/
├── core/                    # Django core app
├── accounts/                # Authentication & Authorization
├── social/                 # Social features (posts, profiles)
├── agents/                 # Ollama-powered agents
└── lib/                     # Flutter application
    └── features/           # Feature folders
```

## License

Apache License 2.0
