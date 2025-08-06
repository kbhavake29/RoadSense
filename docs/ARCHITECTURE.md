# RoadSense AI - Architecture Documentation

## Overview

RoadSense AI is a comprehensive mobile road condition detection system that uses inertial sensors, machine learning, and cloud infrastructure to provide real-time road condition analysis.

## System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Mobile App    │    │   Backend API   │    │   ML Service    │
│   (Flutter)     │◄──►│   (FastAPI)     │◄──►│   (Python)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Local Cache   │    │   PostgreSQL    │    │   Model Store   │
│   (SQLite)      │    │   Database      │    │   (S3)          │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   AWS Cloud     │
                       │   Infrastructure│
                       └─────────────────┘
```

## Components

### 1. Mobile Application (Flutter)

**Location**: `mobile_app/`

**Key Features**:
- Real-time sensor data collection (accelerometer, gyroscope, GPS)
- Offline data storage and synchronization
- Road condition visualization
- User authentication and profile management
- Route tracking and history

**Architecture**:
- **State Management**: Provider pattern
- **Local Storage**: SQLite + SharedPreferences
- **Network Layer**: HTTP/Dio for API communication
- **Sensors**: sensors_plus package for device sensors
- **UI**: Material Design 3 with custom theme

**Key Files**:
- `lib/main.dart` - App entry point
- `lib/providers/` - State management
- `lib/services/` - API and sensor services
- `lib/screens/` - UI screens
- `lib/models/` - Data models

### 2. Backend API (FastAPI)

**Location**: `backend/`

**Key Features**:
- RESTful API for mobile app
- User authentication and authorization
- Sensor data processing and storage
- Real-time data streaming
- Analytics and reporting

**Architecture**:
- **Framework**: FastAPI with async/await
- **Database**: SQLAlchemy ORM with PostgreSQL
- **Authentication**: JWT tokens
- **Validation**: Pydantic models
- **Documentation**: Auto-generated OpenAPI/Swagger

**Key Files**:
- `app/main.py` - API entry point
- `app/api/v1/` - API endpoints
- `app/models/` - Database models
- `app/schemas/` - Pydantic schemas
- `app/services/` - Business logic

### 3. Machine Learning Service

**Location**: `ml_services/`

**Key Features**:
- Road condition classification
- Real-time model inference
- Model training and versioning
- Feature engineering
- Model performance monitoring

**Architecture**:
- **Framework**: FastAPI for API
- **ML Library**: scikit-learn + TensorFlow
- **Model Storage**: S3 + local cache
- **Feature Engineering**: Custom preprocessing pipeline
- **Model Versioning**: Semantic versioning

**Key Files**:
- `road_condition_model.py` - ML model implementation
- `train_model.py` - Model training script
- `main.py` - ML service API

### 4. AWS Infrastructure

**Location**: `aws_infrastructure/`

**Components**:
- **VPC**: Network isolation and security
- **ECS**: Container orchestration
- **RDS**: Managed PostgreSQL database
- **S3**: Object storage for models and data
- **Lambda**: Serverless functions
- **API Gateway**: API management
- **CloudWatch**: Monitoring and logging
- **DynamoDB**: NoSQL database for real-time data

## Data Flow

### 1. Sensor Data Collection

```
Mobile Device → Sensor Data → Local Processing → API Upload → Backend Storage
```

1. **Collection**: Mobile app collects accelerometer, gyroscope, and GPS data
2. **Processing**: Local ML analysis for immediate feedback
3. **Upload**: Batch upload to backend API
4. **Storage**: Data stored in PostgreSQL with metadata

### 2. Road Condition Analysis

```
Sensor Data → Feature Engineering → ML Model → Classification → Results
```

1. **Feature Engineering**: Extract statistical features from sensor data
2. **Model Inference**: Use trained ML model for classification
3. **Classification**: Determine road condition type and confidence
4. **Results**: Return classification with metadata

### 3. Real-time Processing

```
Mobile App → WebSocket → Backend → ML Service → Real-time Updates
```

1. **WebSocket Connection**: Real-time communication
2. **Stream Processing**: Continuous data processing
3. **Live Updates**: Immediate road condition feedback

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    name VARCHAR,
    phone_number VARCHAR,
    profile_image_url VARCHAR,
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP,
    last_login_at TIMESTAMP,
    preferences JSONB
);
```

### Sensor Data Table
```sql
CREATE TABLE sensor_data (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    device_id VARCHAR,
    accelerometer_x FLOAT,
    accelerometer_y FLOAT,
    accelerometer_z FLOAT,
    gyroscope_x FLOAT,
    gyroscope_y FLOAT,
    gyroscope_z FLOAT,
    latitude FLOAT,
    longitude FLOAT,
    altitude FLOAT,
    speed FLOAT,
    timestamp TIMESTAMP DEFAULT NOW(),
    metadata JSONB
);
```

### Road Conditions Table
```sql
CREATE TABLE road_conditions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    sensor_data_id INTEGER REFERENCES sensor_data(id),
    condition_type VARCHAR NOT NULL,
    confidence FLOAT NOT NULL,
    latitude FLOAT,
    longitude FLOAT,
    timestamp TIMESTAMP DEFAULT NOW(),
    description TEXT,
    metadata JSONB
);
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/logout` - User logout
- `GET /api/v1/auth/me` - Get current user

### Sensor Data
- `POST /api/v1/sensor/data` - Upload sensor data
- `GET /api/v1/sensor/history` - Get historical data
- `GET /api/v1/sensor/analytics` - Get analytics

### Road Conditions
- `POST /api/v1/road-conditions` - Create road condition
- `GET /api/v1/road-conditions` - Get road conditions
- `GET /api/v1/road-conditions/{id}` - Get specific condition

### Machine Learning
- `POST /api/v1/ml/analyze` - Analyze sensor data
- `GET /api/v1/ml/history` - Get ML history
- `POST /api/v1/ml/train` - Train model (admin)

## Security

### Authentication
- JWT tokens for API access
- Password hashing with bcrypt
- Token expiration and refresh

### Data Protection
- HTTPS encryption for all communications
- Database encryption at rest
- Input validation and sanitization
- Rate limiting and DDoS protection

### Privacy
- GDPR compliance for user data
- Data anonymization for analytics
- User consent management
- Data retention policies

## Performance

### Optimization Strategies
- **Caching**: Redis for session and data caching
- **CDN**: CloudFront for static assets
- **Database**: Connection pooling and indexing
- **ML**: Model caching and batch processing
- **Mobile**: Offline-first architecture

### Monitoring
- **Application**: CloudWatch metrics and logs
- **Database**: RDS performance insights
- **ML**: Model performance tracking
- **Mobile**: Crash reporting and analytics

## Deployment

### Development
```bash
# Setup project
./scripts/setup.sh

# Start services
./scripts/start_backend.sh
./scripts/start_ml_service.sh
./scripts/start_flutter.sh
```

### Production
```bash
# Deploy to AWS
cd aws_infrastructure/terraform
terraform init
terraform plan
terraform apply
```

### Docker
```bash
# Run with Docker Compose
docker-compose up -d
```

## Future Enhancements

### Planned Features
- **Real-time Maps**: Integration with mapping services
- **Community Features**: User reports and ratings
- **Advanced ML**: Deep learning models
- **IoT Integration**: Connected vehicle data
- **Predictive Analytics**: Road condition forecasting

### Scalability
- **Microservices**: Service decomposition
- **Event Streaming**: Apache Kafka integration
- **Global Deployment**: Multi-region setup
- **Edge Computing**: Local processing optimization

## Contributing

### Development Guidelines
- **Code Style**: Follow language-specific conventions
- **Testing**: Unit and integration tests
- **Documentation**: Comprehensive API docs
- **Security**: Regular security audits
- **Performance**: Continuous monitoring

### Technology Stack
- **Frontend**: Flutter/Dart
- **Backend**: Python/FastAPI
- **Database**: PostgreSQL
- **ML**: scikit-learn/TensorFlow
- **Cloud**: AWS
- **Infrastructure**: Terraform
- **Monitoring**: CloudWatch
- **CI/CD**: GitHub Actions 