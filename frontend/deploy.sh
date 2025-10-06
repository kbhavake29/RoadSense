#!/bin/bash

echo "🚀 Deploying RoadSense Frontend to Vercel..."
echo ""

# Check if vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "📦 Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Check if we're in the frontend directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Not in frontend directory. Please cd to frontend/ first."
    exit 1
fi

# Check for environment variables
if [ ! -f ".env.production" ]; then
    echo "⚠️  Warning: .env.production not found."
    echo "Please create .env.production with your production API URLs:"
    echo ""
    echo "VITE_API_URL=https://your-backend-api.com"
    echo "VITE_WS_URL=wss://your-backend-api.com"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Build the project locally first to catch any errors
echo "🔨 Building project locally..."
npm run build

if [ $? -eq 0 ]; then
    echo "✅ Local build successful!"
    echo ""
    
    # Ask which deployment type
    echo "Select deployment type:"
    echo "1) Preview deployment (test)"
    echo "2) Production deployment"
    read -p "Enter choice (1 or 2): " choice
    
    if [ "$choice" = "1" ]; then
        echo "🌐 Deploying preview..."
        vercel
    elif [ "$choice" = "2" ]; then
        echo "🚀 Deploying to production..."
        vercel --prod
    else
        echo "❌ Invalid choice"
        exit 1
    fi
    
    echo ""
    echo "✅ Deployment complete!"
    echo "Visit your deployment URL shown above"
    
else
    echo "❌ Build failed. Please fix errors before deploying."
    exit 1
fi