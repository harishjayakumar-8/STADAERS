# STADAERS

## Smart Traffic Accident Detection and Emergency Response System

### Overview

STADAERS is an AI-powered accident detection system developed using Deep Learning and Computer Vision techniques. The system uses the YOLO object detection model to identify road accidents in real time through live camera monitoring and automatically generates emergency alerts.

### Features

* Real-time accident detection using YOLO
* Live camera monitoring
* Automated Email Alert System
* SMS Notification Support
* Detection History Tracking
* User Dashboard
* Admin Dashboard
* Accident Snapshot Capture
* MySQL Database Integration

### Technologies Used

* Python
* Flask
* OpenCV
* YOLO (Ultralytics)
* MySQL
* HTML
* CSS
* JavaScript
* Bootstrap

### Project Structure

```text
app.py                  # Main Flask Application
Main.py                 # Detection Module
NewTra.py               # Model Training Module
templates/              # HTML Templates
static/                 # CSS, JS and Assets
runs/                   # Trained YOLO Model
1accidentpredictiondb.sql # Database Script
```

### Installation

1. Clone Repository

```bash
git clone https://github.com/harishjayakumar-8/STADAERS.git
```

2. Install Dependencies

```bash
pip install -r requirements.txt
```

3. Import Database

```sql
1accidentpredictiondb.sql
```

4. Run Application

```bash
python app.py
```

### Future Enhancements

* GPS-based accident location tracking
* Integration with emergency services
* Mobile application support
* Cloud deployment
* Improved accident severity classification

### Author

Harish J

Master of Computer Applications (MCA)

Dr. M.G.R. Educational and Research Institute
