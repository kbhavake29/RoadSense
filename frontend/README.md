# RoadSense AI - Web Frontend

Modern React-based web dashboard for RoadSense AI road condition detection system.

## Features

- 📊 **Real-time Dashboard** - Live updates of road conditions
- 🗺️ **Interactive Map** - Visualize road conditions geographically
- 📈 **Analytics** - Trend analysis and reporting
- 🔔 **Notifications** - Real-time alerts for critical issues
- 👥 **User Management** - Authentication and profiles
- 📱 **Responsive Design** - Works on all devices

## Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Styling
- **Lucide React** - Icons
- **Axios** - HTTP client
- **WebSocket** - Real-time communication

## Prerequisites

- Node.js 16+ 
- npm or yarn
- Backend API running (see ../backend)

## Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your configuration:
   ```env
   VITE_API_URL=http://localhost:8000
   VITE_WS_URL=ws://localhost:8000
   ```

3. **Run development server:**
   ```bash
   npm run dev
   ```
   
   The app will be available at `http://localhost:3000`

## Development

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

### Project Structure

```
src/
├── components/          # Reusable components
│   ├── common/         # Shared components
│   ├── dashboard/      # Dashboard components
│   └── map/            # Map components
├── services/           # API and service integrations
│   └── api.js         # API client
├── hooks/              # Custom React hooks
├── utils/              # Utility functions
├── App.jsx            # Main application component
├── main.jsx           # Application entry point
└── index.css          # Global styles
```

## Backend Integration

The frontend expects the following API endpoints:

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/conditions` - Get road conditions list
- `GET /api/conditions/{id}` - Get specific condition

### Real-time
- `WS /ws/realtime` - WebSocket connection for live updates

### Analytics
- `GET /api/analytics` - Get analytics data
- `GET /api/analytics/heatmap` - Get heatmap data

## Building for Production

1. **Build the application:**
   ```bash
   npm run build
   ```

2. **The build output will be in the `dist/` directory**

3. **Preview the production build:**
   ```bash
   npm run preview
   ```

## Deployment

### Option 1: AWS S3 + CloudFront

```bash
# Build the app
npm run build

# Upload to S3
aws s3 sync dist/ s3://your-bucket-name

# Invalidate CloudFront cache
aws cloudfront create-invalidation --distribution-id YOUR_DIST_ID --paths "/*"
```

### Option 2: Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Option 3: Netlify

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Deploy
netlify deploy --prod
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| VITE_API_URL | Backend API URL | http://localhost:8000 |
| VITE_WS_URL | WebSocket URL | ws://localhost:8000 |
| VITE_GOOGLE_MAPS_API_KEY | Google Maps API key | - |
| VITE_MAPBOX_TOKEN | Mapbox token | - |

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

MIT License - see LICENSE file for details