# SGIVA Frontend - React Application

Frontend application for SGIVA (Système de Gestion Intégrée de la Vallée de l'Artibonite)

## Setup Instructions

1. Install dependencies:
```bash
npm install
```

2. Create environment file:
```bash
cp .env.example .env
```

3. Start development server:
```bash
npm run dev
```

4. Build for production:
```bash
npm run build
```

## Features

- **Multilingual Support**: French, Haitian Creole, and English
- **Responsive Design**: Mobile-first with Tailwind CSS
- **Interactive Maps**: Leaflet.js for infrastructure visualization
- **Real-time Updates**: WebSocket support for messaging
- **Modern UI**: Clean, professional interface with Lucide icons

## Project Structure

- `src/components/` - Reusable UI components
- `src/pages/` - Page components
- `src/contexts/` - React contexts (Auth, etc.)
- `src/lib/` - Utility functions and API client
- `src/hooks/` - Custom React hooks
- `src/types/` - TypeScript type definitions

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
