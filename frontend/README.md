# Todo App Frontend

A modern, responsive Todo application built with Next.js, TypeScript, and Tailwind CSS.

## Features

- 🔐 **JWT Authentication**: Secure login and registration with token management
- 📱 **Responsive Design**: Works on mobile, tablet, and desktop
- ⚡ **Real-time Updates**: Instant task updates without page refresh
- 🎨 **Modern UI**: Beautiful UI with smooth animations and transitions
- 🔒 **Auto Token Refresh**: Automatic token refresh for seamless experience
- 🔄 **CRUD Operations**: Full create, read, update, delete functionality

## Tech Stack

- **Frontend**: Next.js 14, React, TypeScript
- **Styling**: Tailwind CSS, Framer Motion for animations
- **Icons**: React Icons, Heroicons
- **HTTP Client**: Axios with interceptors
- **Build Tool**: Next.js built-in bundler

## Installation

1. Make sure you have Node.js installed on your system
2. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the development server:
   ```bash
   npm run dev
   ```

## Environment Variables

The application uses the following environment variable:

- `NEXT_PUBLIC_BACKEND_URL`: The URL of your backend API (default: http://localhost:8000)

## Available Scripts

- `npm run dev`: Starts the development server
- `npm run build`: Builds the application for production
- `npm run start`: Starts the production server
- `npm run lint`: Runs ESLint to check for code issues

## API Integration

The frontend communicates with the backend API at the specified `NEXT_PUBLIC_BACKEND_URL`. It handles:

- User authentication (login/register)
- Task management (CRUD operations)
- Token storage and refresh
- Error handling

## Project Structure

```
src/
├── app/                 # Next.js 13+ App Router pages
│   ├── login/          # Login page
│   ├── globals.css     # Global styles
│   └── layout.tsx      # Root layout
├── lib/                # Utilities and API clients
│   ├── api-client.ts   # API client with interceptors
│   └── auth-storage.ts # Authentication utilities
```

## Authentication Flow

1. User logs in with username/email and password
2. Credentials are sent to the backend
3. Backend returns access and refresh tokens
4. Tokens are stored in localStorage
5. Subsequent requests include the access token in headers
6. When access token expires, it's automatically refreshed using the refresh token

## Development

The application uses Next.js App Router and follows modern React patterns. All API calls are handled through the centralized API client with proper error handling and token management.

## Deployment

The application is configured for static export. Run `npm run build` to create an optimized build that can be deployed to any static hosting service.