#!/bin/bash
cd ml_services
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8001
