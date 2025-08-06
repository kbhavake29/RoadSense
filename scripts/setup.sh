#!/bin/bash

# RoadSense AI - Setup Script
# This script sets up the entire RoadSense project

set -e

echo "🚀 RoadSense AI - Project Setup"
echo "================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required tools are installed
check_requirements() {
    print_status "Checking system requirements..."
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.9+"
        exit 1
    fi
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 is not installed. Please install pip"
        exit 1
    fi
    
    # Check Node.js (for Flutter)
    if ! command -v node &> /dev/null; then
        print_warning "Node.js is not installed. This is optional for development."
    fi
    
    # Check Docker (optional)
    if ! command -v docker &> /dev/null; then
        print_warning "Docker is not installed. This is optional for containerization."
    fi
    
    print_success "System requirements check completed"
}

# Setup Python virtual environments
setup_python_envs() {
    print_status "Setting up Python virtual environments..."
    
    # Backend environment
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    deactivate
    cd ..
    
    # ML services environment
    cd ml_services
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    deactivate
    cd ..
    
    print_success "Python environments setup completed"
}

# Setup Flutter (if available)
setup_flutter() {
    print_status "Setting up Flutter mobile app..."
    
    if command -v flutter &> /dev/null; then
        cd mobile_app
        flutter pub get
        cd ..
        print_success "Flutter dependencies installed"
    else
        print_warning "Flutter is not installed. Please install Flutter SDK to build the mobile app."
        print_status "You can install Flutter from: https://flutter.dev/docs/get-started/install"
    fi
}

# Train ML model
train_ml_model() {
    print_status "Training machine learning model..."
    
    cd ml_services
    source venv/bin/activate
    python train_model.py
    deactivate
    cd ..
    
    print_success "ML model training completed"
}

# Setup database
setup_database() {
    print_status "Setting up database..."
    
    # Create database directory
    mkdir -p backend/data
    
    # Initialize database (this would be done by Alembic in a real setup)
    print_status "Database setup completed (using SQLite for development)"
}

# Create environment files
create_env_files() {
    print_status "Creating environment configuration files..."
    
    # Backend .env
    cat > backend/.env << EOF
# RoadSense AI Backend Configuration
DEBUG=True
ENVIRONMENT=development
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///./data/roadsense.db
REDIS_URL=redis://localhost:6379

# AWS Configuration (optional for development)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1
AWS_S3_BUCKET=roadsense-data-dev
AWS_DYNAMODB_TABLE=roadsense-data-dev

# ML Configuration
ML_MODEL_PATH=models/road_condition_model.pkl
ML_MODEL_VERSION=1.0.0
EOF

    # ML services .env
    cat > ml_services/.env << EOF
# RoadSense AI ML Services Configuration
DEBUG=True
ENVIRONMENT=development

# AWS Configuration (optional for development)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1
AWS_S3_BUCKET=roadsense-models-dev

# Model Configuration
MODEL_PATH=models/road_condition_model.pkl
MODEL_VERSION=1.0.0
EOF

    print_success "Environment files created"
}

# Create Docker Compose file
create_docker_compose() {
    print_status "Creating Docker Compose configuration..."
    
    cat > docker-compose.yml << EOF
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: roadsense
      POSTGRES_USER: roadsense
      POSTGRES_PASSWORD: roadsense123
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - roadsense-network

  # Redis Cache
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    networks:
      - roadsense-network

  # Backend API
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://roadsense:roadsense123@postgres:5432/roadsense
      - REDIS_URL=redis://redis:6379
    depends_on:
      - postgres
      - redis
    networks:
      - roadsense-network

  # ML Service
  ml-service:
    build:
      context: ./ml_services
      dockerfile: Dockerfile
    ports:
      - "8001:8000"
    environment:
      - MODEL_PATH=/app/models/road_condition_model.pkl
    volumes:
      - ./ml_services/models:/app/models
    networks:
      - roadsense-network

volumes:
  postgres_data:

networks:
  roadsense-network:
    driver: bridge
EOF

    print_success "Docker Compose file created"
}

# Create development scripts
create_dev_scripts() {
    print_status "Creating development scripts..."
    
    # Start backend script
    cat > scripts/start_backend.sh << 'EOF'
#!/bin/bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
EOF

    # Start ML service script
    cat > scripts/start_ml_service.sh << 'EOF'
#!/bin/bash
cd ml_services
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8001
EOF

    # Start Flutter script
    cat > scripts/start_flutter.sh << 'EOF'
#!/bin/bash
cd mobile_app
flutter run
EOF

    # Make scripts executable
    chmod +x scripts/start_backend.sh
    chmod +x scripts/start_ml_service.sh
    chmod +x scripts/start_flutter.sh
    
    print_success "Development scripts created"
}

# Main setup function
main() {
    print_status "Starting RoadSense AI project setup..."
    
    # Check requirements
    check_requirements
    
    # Setup Python environments
    setup_python_envs
    
    # Setup Flutter
    setup_flutter
    
    # Setup database
    setup_database
    
    # Create environment files
    create_env_files
    
    # Create Docker Compose
    create_docker_compose
    
    # Create development scripts
    create_dev_scripts
    
    # Train ML model
    train_ml_model
    
    print_success "🎉 RoadSense AI project setup completed!"
    echo ""
    echo "Next steps:"
    echo "1. Start the backend: ./scripts/start_backend.sh"
    echo "2. Start the ML service: ./scripts/start_ml_service.sh"
    echo "3. Start the Flutter app: ./scripts/start_flutter.sh"
    echo "4. Or use Docker: docker-compose up"
    echo ""
    echo "API Documentation will be available at:"
    echo "- Backend: http://localhost:8000/docs"
    echo "- ML Service: http://localhost:8001/docs"
    echo ""
    echo "Happy coding! 🚗📱"
}

# Run main function
main "$@" 