# Pokémon Battle Game

## Overview

This is a turn-based Pokémon battle game built with Flask. Players select a Pokémon, choose a battle arena, and engage in strategic combat against an AI opponent. The game features multiple Pokémon with unique stats and abilities, different battle arenas with special effects, and an intelligent AI system that adapts its strategy based on battle conditions.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses a template-based frontend with Jinja2 templating engine and Bootstrap for responsive design. The UI is structured around a multi-screen flow:
- **Menu System**: Main menu leading to player selection, AI selection, map selection, battle screen, and game over screen
- **Component Design**: Reusable card-based components for Pokémon and map selection with custom CSS animations
- **Progressive Enhancement**: JavaScript handles client-side interactions and animations while maintaining server-side functionality

### Backend Architecture
The backend follows a modular Flask application structure:
- **Route Handlers** (app.py): Manages user flow, session state, and screen transitions
- **Game Logic** (game_logic.py): Contains battle mechanics, damage calculations, and AI decision-making algorithms
- **Data Layer** (pokemon_data.py): Provides static game data including Pokémon stats, attacks, and map configurations
- **Session Management**: Uses Flask sessions to maintain game state across requests without requiring database persistence

### Data Storage
The application uses in-memory data storage with no external database requirements:
- **Static Data**: Pokémon, attacks, and maps are defined as Python dictionaries
- **Session State**: Game progress, selected Pokémon, current HP, and battle state stored in Flask sessions
- **Temporary Storage**: Battle calculations and AI decisions computed on-demand

### Game Logic Design
The core game mechanics implement strategic turn-based combat:
- **Damage System**: Combines base attack power with Pokémon strength and randomization for realistic battle variation
- **AI Strategy**: Context-aware AI that adjusts behavior based on health percentages and battle conditions
- **Map Effects**: Environmental modifiers that can influence battle outcomes (framework in place)

### User Interface Flow
The application implements a guided user experience:
1. Main menu with game overview
2. Player Pokémon selection with detailed stats
3. AI opponent selection 
4. Battle arena/map selection
5. Turn-based battle interface
6. Game over screen with battle summary

## External Dependencies

### Core Framework
- **Flask**: Web framework for routing, templating, and session management
- **Jinja2**: Template engine for dynamic HTML generation

### Frontend Libraries
- **Bootstrap 5.3.0**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for visual elements and UI enhancement

### Development Dependencies
- **Python Built-ins**: Uses `random`, `os`, and `logging` modules for game mechanics and configuration
- **Static Assets**: Custom CSS and JavaScript files for game-specific styling and interactions

The application is designed to run as a standalone Flask server without requiring external databases, APIs, or third-party services, making it completely self-contained and easy to deploy.