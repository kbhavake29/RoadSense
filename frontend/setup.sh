#!/bin/bash

echo "🚀 Setting up RoadSense Frontend..."

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16+ first."
    exit 1
fi

echo "✅ Node.js $(node -v) detected"

# Create necessary directories
echo "📁 Creating project structure..."
mkdir -p src/components/common
mkdir -p src/components/dashboard
mkdir -p src/components/map
mkdir -p src/services
mkdir -p src/hooks
mkdir -p src/utils
mkdir -p public

# Install dependencies
echo "📦 Installing dependencies..."
npm install

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "⚙️  Creating .env file..."
    cp .env.example .env
    echo "✅ Created .env file. Please update it with your configuration."
else
    echo "✅ .env file already exists"
fi

# Create public assets
echo "🎨 Setting up public assets..."
cat > public/vite.svg << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 8 12 3 21 8 12 13 3 8"></polyline><polyline points="3 16 12 21 21 16"></polyline></svg>
EOF

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Update .env with your backend API URL"
echo "  2. Run 'npm run dev' to start the development server"
echo "  3. Visit http://localhost:3000"
echo ""
echo "Happy coding! 🎉"