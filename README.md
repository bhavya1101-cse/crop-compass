# CropCompass

**AI-Powered Crop-to-Market Decision Support for Smallholder Farmers**

CropCompass is an AI-powered decision support platform designed to help smallholder farmers make better crop-treatment and selling decisions from a single, farmer-friendly dashboard.

## 🌱 Problem

Farmers often have access to individual pieces of information—such as crop disease identification or market prices—but still need to connect those signals themselves.

CropCompass brings these inputs together to answer two practical questions:

* **What should I do about my crop?**
* **When and where should I consider selling it?**

## 🚀 Core Features

### 1. Crop Health Analysis

Farmers upload a leaf image and select their crop. An image-classification model identifies a disease from the supported disease classes and provides a management action rather than only displaying a disease label.

### 2. Market Intelligence

The platform provides agricultural market-price information, including:

* Benchmark prices
* Nearby-market comparisons
* Short-term price trends
* Market data visualization

The project can use AGMARKNET/public agricultural market-price data or a clearly labelled mock/snapshot dataset.

### 3. Explainable Decision Engine

Crop health and market signals are combined to generate a plain-language recommendation:

* **TREAT**
* **SELL NOW**
* **WAIT**
* **SELL PARTIALLY**

The system also explains the reasoning behind the recommendation.

For example:

> **TREAT CROP + CONSIDER PARTIAL SALE**

This could be produced when a crop requires treatment while its market-price trend is rising.

### 4. Farmer Dashboard

The main dashboard brings crop diagnosis, market intelligence, and the final recommendation together so farmers do not have to piece information together from multiple sources.

## 💡 What Makes CropCompass Different?

Many agricultural AI applications stop at:

**Upload leaf → Identify disease**

CropCompass goes further:

**Crop Health + Market Intelligence → Explainable Decision**

The goal is to turn fragmented agricultural information into one actionable recommendation.

Recommendations are intended as guidance based on available inputs, not guaranteed outcomes.

## 🏗️ Technology Stack

### Frontend

* React.js
* HTML5
* CSS3
* Tailwind CSS
* Chart.js
* Axios / Fetch API

### Backend

* Python
* FastAPI
* Pydantic
* Uvicorn

### AI/ML

* TensorFlow or PyTorch
* Transfer learning
* Scikit-learn
* Pandas
* NumPy
* Pillow

### Market Intelligence

* AGMARKNET / public agricultural market-price dataset
* Pandas for cleaning, filtering, and trend calculation

### Database & Authentication

* MySQL
* JWT authentication

### Development

* Git
* GitHub
* VS Code
* PowerShell

### Deployment

* Frontend: Vercel
* Backend: Render
* Database: Hosted MySQL

## 🔄 System Flow

```text
Farmer
   │
   ▼
Upload Leaf Image + Select Crop
   │
   ▼
Crop Health Analysis
   │
   ├──────────────┐
   ▼              ▼
Disease        Market Data
Detection      & Trends
   │              │
   └──────┬───────┘
          ▼
   Explainable Decision Engine
          │
          ▼
   Farmer Dashboard
          │
          ▼
TREAT / SELL NOW / WAIT / SELL PARTIALLY
```

## 🎯 Project Scope

For the initial implementation, CropCompass is scoped around **2–3 crops with well-documented disease classes**. A mock or snapshot market dataset can be used instead of depending on a live market API.

The Decision Engine is deliberately implemented as transparent, rule-based logic so that the core system remains feasible while allowing the decision logic to evolve into a learned model later.

## 📌 Expected Impact

CropCompass targets smallholder farmers who may lack easy access to agricultural extension services and need to make treatment and selling decisions with incomplete information.

By combining crop-health information with market intelligence, the platform aims to make those decisions clearer, more understandable, and more actionable.

## ⚠️ Disclaimer

CropCompass provides decision-support guidance based on the information available to the system. Its recommendations are not guaranteed outcomes and should not be treated as a substitute for professional agricultural advice.

## 👥 Project

**CropCompass — An AI-Powered Crop-to-Market Decision Support for Smallholder Farmers**

Developed for the **AgriTech Revolution** track of the **DEMUX 3.0 National Level 24-Hour Hackathon**.
