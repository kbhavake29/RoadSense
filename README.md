# RoadSense AI - Mobile Road Condition Detection

A cross-platform mobile application using Flutter with Python microservices and AWS that detects road conditions through inertial sensor data with real-time ML classification.

## Features

- **Real-time Road Condition Detection**: Uses device inertial sensors to detect road conditions
- **Machine Learning Classification**: Real-time ML classification of road conditions
- **Cross-platform Mobile App**: Built with Flutter for iOS and Android
- **Microservices Architecture**: Python-based backend services
- **AWS Integration**: Cloud infrastructure and services
- **Sensor Data Processing**: Inertial sensor data analysis

## Architecture

```
RoadSense/
├── mobile_app/          # Flutter mobile application
├── backend/             # Python microservices
├── ml_services/         # Machine learning services
├── aws_infrastructure/  # AWS deployment and infrastructure
├── docs/               # Documentation
└── scripts/            # Utility scripts
```

## 🛠️ Tech Stack

- **Frontend**: Flutter (Dart)
- **Backend**: Python (FastAPI, Flask)
- **ML/AI**: TensorFlow, scikit-learn, pandas
- **Cloud**: AWS (Lambda, S3, DynamoDB, API Gateway)
- **Database**: PostgreSQL, DynamoDB
- **Real-time**: WebSockets, AWS IoT
- **Sensors**: Accelerometer, Gyroscope, GPS

## 📱 Mobile App Features

- Real-time sensor data collection
- Road condition visualization
- Offline data storage
- User authentication
- Route tracking
- Condition history

## 🔧 Backend Services

- **Sensor Data Service**: Processes and validates sensor data
- **ML Classification Service**: Real-time road condition classification
- **User Management Service**: Authentication and user profiles
- **Data Storage Service**: Manages data persistence
- **Notification Service**: Real-time alerts and notifications

## Quick Start

### Prerequisites

- Flutter SDK (3.0+)
- Python 3.9+
- AWS CLI
- Docker (optional)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd RoadSense
   ```

2. **Setup Mobile App**
   ```bash
   cd mobile_app
   flutter pub get
   flutter run
   ```

3. **Setup Backend Services**
   ```bash
   cd backend
   pip install -r requirements.txt
   python main.py
   ```

4. **Setup ML Services**
   ```bash
   cd ml_services
   pip install -r requirements.txt
   python train_model.py
   ```

5. **Deploy to AWS**
   ```bash
   cd aws_infrastructure
   terraform init
   terraform apply
   ```

## 📊 Road Condition Categories

- **Smooth**: Normal road conditions
- **Rough**: Uneven surface
- **Pothole**: Deep road damage
- **Speed Bump**: Traffic calming device
- **Construction**: Road work area

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request
