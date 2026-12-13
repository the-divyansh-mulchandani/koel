# Koel - Gaming Community Platform

A minimal, modular, and extendable full-stack gaming community platform built with Django (Python).

## Architecture

- **Backend**: Django MVC architecture with 4 apps (`core`, `accounts`, `social`, `agents`)
- **AI Backend**: Ollama for agent-powered features
- **Infrastructure**: Redis, Apache Kafka, Docker Compose

## Features

### Authentication & Security
- JWT OAuth with access and refresh tokens
- Role-based authorization (User, Moderator, Admin)
- Brute-force protection (5 failed attempts lockout)
- OTP verification with SMTP fallback (`012345`)
- Helmet-equivalent security headers

### Gaming Community Features
- Game posts, threads/replies, likes, reposts, bookmarks
- User profiles and follow system
- Real-time notifications for game events
- Admin dashboard for moderation
- Game-specific content filtering (ESRB ratings)
- Tournament announcements and event management

### Agents (Ollama-Powered)
- Postman: Voice/Chat Customer Support Agent
- Mail Guard: Spam & Flooding Inspector

## Gaming Niche Features

Koel is wrapped around a gaming community niche with the following features:

- Game-specific posts and discussions about video games
- User profiles optimized for gamers (game stats, favorite titles)
- Real-time notifications for game-related events
- Content filtering by ESRB ratings
- Tournament announcements and event management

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

# Run the gaming community platform
python manage.py runserver
```

## Project Structure

```
koel/
├── core/                    # Django core app (settings, middleware)
├── accounts/                # Authentication & Authorization
├── social/                 # Gaming community features (posts, profiles)
├── agents/                 # Ollama-powered gaming agents
└── logs/                    # Application logs

## License

Apache License 2.0
