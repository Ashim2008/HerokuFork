# Heroku Userbot Project

## Overview
This project is a Telegram userbot called "Heroku" that provides a web-based interface for configuration and management. The userbot is built with Python and uses aiohttp for its web server component.

## Recent Changes (September 9, 2025)
- **Project Import**: Successfully imported the Heroku userbot project from GitHub
- **Dependency Configuration**: Installed all required Python dependencies including heroku-tl-new, aiohttp, aiogram, and related packages
- **Replit Environment Setup**: Modified web server configuration to bind to 0.0.0.0:5000 for Replit compatibility
- **Workflow Configuration**: Set up workflow to run the userbot with web interface on port 5000
- **Deployment Configuration**: Configured for VM deployment target suitable for persistent userbot operation

## Project Architecture
- **Main Entry**: `heroku/__main__.py` - Application entry point with dependency management
- **Core Logic**: `heroku/main.py` - Main userbot logic and Telegram client management
- **Web Interface**: `heroku/web/core.py` - Web server for configuration and management
- **Module System**: `heroku/modules/` - Extensible module system for userbot functionality
- **Web Resources**: `web-resources/` - Static files and templates for web interface

## Key Features
- Telegram userbot with extensive module system
- Web-based configuration and management interface
- Support for multiple Telegram accounts
- Inline bot functionality
- Security features and API protection
- Module marketplace and loader system

## Dependencies
- Python 3.9+ (currently using Python 3.12)
- heroku-tl-new (Telegram client library)
- aiohttp (web server)
- aiogram (Telegram bot framework)
- Various supporting libraries (jinja2, aiofile, gitpython, etc.)

## Configuration
The application requires Telegram API credentials (API ID and Hash) which can be obtained from https://my.telegram.org/apps. These are configured through the web interface on first startup.

## Usage
The application starts automatically via the configured workflow and provides a web interface for initial setup and ongoing management. Access the web interface through the Replit preview to configure your Telegram API credentials and start using the userbot.

## Security Notes
This userbot includes security features but users should be cautious about:
- Installing modules from untrusted sources
- Using commands that could potentially cause account restrictions
- Sharing session files or API credentials

## Deployment
Configured for VM deployment to maintain persistent operation as required for a Telegram userbot.