# NETGUARD – Advanced Network Security Monitoring System

### Project Overview

NETGUARD is a Python Flask-based web application developed to monitor network activity and display network statistics through an interactive web dashboard.

The application collects network information using the PSUtil library and presents the collected data using a clean dashboard with interactive charts and security event information.

## Key Features

- **Network Data Monitoring:** Displays total data sent and received in MB.
- **Active Connections:** Shows the number of established network connections.
- **Packet Statistics:** Displays packets sent and received.
- **Network Traffic Visualization:** Presents network statistics using Chart.js.
- **Security Event Monitoring:** Displays sample security events with severity levels.
- **System Uptime:** Shows application running time in minutes.
- **Live Clock:** Displays the current date and time.
- **Automatic Refresh:** Updates dashboard information every 5 seconds.
- **Health Check:** Provides an application status endpoint.

## Technologies Used

| Technology | Description |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| PSUtil | Network statistics collection |
| HTML5 | Frontend structure |
| CSS3 | Dashboard styling |
| JavaScript | Dynamic dashboard updates |
| Chart.js | Network traffic visualization |

## Project Structure

```text
Advanced_Network_Security_Monitoring_System/
│
├── app.py
│
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Advanced_Network_Security_Monitoring_System
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Application API Endpoints

| Endpoint | Function |
|---|---|
| `/` | Displays the main dashboard |
| `/api/network` | Returns network statistics and security events |
| `/api/stats` | Returns dashboard statistics and uptime |
| `/api/events` | Returns security event information |
| `/health` | Returns application health status |

## Security Event Information

The dashboard displays demonstration events with three severity levels:

- High
- Medium
- Low

**Note:** The current security events are predefined sample data. The application does not currently perform automatic threat detection or intrusion prevention.

## Project Objective

The main objective of NETGUARD is to develop a web-based network monitoring application that presents network statistics, connection information and security event demonstrations through an interactive dashboard.

## Future Enhancements

- Advanced network traffic analysis
- Real-time security event detection
- Improved network visualization
- Historical network statistics
- Enhanced alert management

## Developed By

**Lakshman S.**

Computer Science and Engineering

## Project Name

**NETGUARD – Advanced Network Security Monitoring System**

