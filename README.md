# 🎯 Smart Object Classification & Region Monitoring System

An AI-powered Computer Vision project that performs **Real-Time Object Classification and Region Monitoring** using **YOLOv8**, **OpenCV**, and **Python**.

The system classifies multiple real-world object categories such as vehicles, humans, and animals from video input and determines whether classified objects are present inside or outside a user-defined Region of Interest (ROI).

---

## 📌 Project Overview

Smart Object Classification & Region Monitoring System is designed to classify various objects appearing in video streams and analyze their presence within a selected monitoring region.

Users can create a custom polygon-based Region of Interest (ROI) and monitor classified objects in real time. The system continuously processes video frames, identifies object categories, and visually indicates whether an object is located inside or outside the defined region.

This project demonstrates the practical implementation of:

- Object Classification
- Deep Learning
- Computer Vision
- Artificial Intelligence
- Region-Based Monitoring
- Video Processing

---

## 🚀 Features

### 🎯 Real-Time Object Classification

The system classifies objects into multiple categories including:

- Cars
- Bikes
- Trucks
- Buses
- Humans
- Animals

### 📍 Region-Based Monitoring

Users can define a custom monitoring zone using a polygon ROI.

Features include:

- Custom ROI Creation
- Automatic ROI Saving
- Automatic ROI Loading
- ROI Reset Functionality

### 🚦 Presence Classification

For every classified object, the system determines:

- Inside ROI
- Outside ROI

### 🎮 Dynamic Category Filtering

Users can switch classification categories during runtime.

### 🖥️ Interactive User Interface

Simple keyboard controls allow quick switching between categories and monitoring modes.

---

## 🏗️ System Workflow

```text
Video Input
      │
      ▼
Frame Processing
      │
      ▼
YOLOv8 Classification Model
      │
      ▼
Object Classification
      │
      ▼
Category Filtering
      │
      ▼
Center Point Calculation
      │
      ▼
ROI Analysis
      │
 ┌────┴────┐
 ▼         ▼
Inside    Outside
ROI       ROI
 ▼         ▼
Visual Classification
      │
      ▼
Display Results
```

---

## 📂 Project Structure

```text
Smart-Object-Classification-System/

├── Classification.py
├── roi_polygon.json
├── yolov8m.pt
├── README.md
└── sample_videos/
```

---

## ⚙️ Technologies Used

### Programming Language

- Python

### Libraries

- OpenCV
- NumPy
- Tkinter
- Ultralytics YOLO

### Core Concepts

- Object Classification
- Deep Learning
- Computer Vision
- Artificial Intelligence
- Region Monitoring

---

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/smart-object-classification-system.git

cd smart-object-classification-system
```

### Install Dependencies

```bash
pip install ultralytics opencv-python numpy
```

---

## 🚀 Running the Project

```bash
python Detection_ALL.py
```

### Steps

1. Launch the application.
2. Select a video file.
3. Create a Region of Interest (ROI).
4. Start real-time object classification and monitoring.

---

## 📍 Creating ROI

1. Run the application.
2. Select a video file.
3. Click four points on the frame.
4. A polygon region will be created automatically.
5. ROI is saved in:

```text
roi_polygon.json
```

6. The saved ROI automatically loads during the next run.

---

## 🎮 Keyboard Controls

| Key | Action |
|------|---------|
| A | Classify All Categories |
| 2 | Bike Classification |
| 4 | Car Classification |
| T | Truck Classification |
| B | Bus Classification |
| H | Human Classification |
| N | Animal Classification |
| R | Reset ROI |
| Q | Quit Application |
| ESC | Exit Application |

---

## 🎯 Supported Classification Categories

### 🚗 Vehicle Classification

- Car
- Motorcycle
- Truck
- Bus

Applications:

- Traffic Analysis
- Parking Monitoring
- Transportation Studies
- Smart City Systems

---

### 👤 Human Classification

- Person

Applications:

- Crowd Observation
- Security Monitoring
- Restricted Area Analysis

---

### 🐾 Animal Classification

- Dog
- Cat
- Horse
- Sheep
- Cow

Applications:

- Livestock Monitoring
- Farm Management
- Wildlife Observation

---

## 🖼️ Visual Indicators

| Indicator | Meaning |
|------------|---------|
| 🔴 Red Bounding Box | Classified Object Inside ROI |
| 🟢 Green Bounding Box | Classified Object Outside ROI |
| 🟡 Yellow Dot | Object Center Point |
| 🔵 Blue Polygon | Active Monitoring Region |

---

## 💡 Real-World Applications

### 🚦 Traffic Monitoring

Monitor classified vehicle categories within selected road regions.

### 🅿️ Smart Parking Systems

Analyze vehicle presence inside parking zones.

### 🔒 Security Surveillance

Monitor human presence in restricted areas.

### 🐄 Livestock Monitoring

Track and classify animals within farm boundaries.

### 🏙️ Smart City Solutions

Perform region-based classification for urban monitoring systems.

### 🏭 Industrial Safety

Monitor human activity around restricted industrial zones.

---

## 🔬 Learning Outcomes

This project helps understand:

- Computer Vision Fundamentals
- Deep Learning-Based Classification
- Multi-Class Classification Systems
- Video Processing Techniques
- Region-Based Analysis
- Real-Time AI Applications
- Human, Vehicle and Animal Classification

---

## 🔮 Future Enhancements

- Unique Object Tracking IDs
- Category Counting
- CSV Report Generation
- Webcam Support
- Dashboard Analytics
- Database Integration


## ⭐ Support

If you found this project useful, consider giving the repository a **Star ⭐**.

---

## 📜 License

This project is licensed under the MIT License.
