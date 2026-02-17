---
title: Restaurant Revenue Prediction
emoji: 🍽️
colorFrom: red
colorTo: red
sdk: streamlit
sdk_version: 1.30.0
app_file: src/app.py
pinned: false
---

# 🍽️ Restaurant Revenue Prediction

Bu proje restoran gelirlerini tahmin eden bir makine öğrenmesi pipeline’ıdır. Kaggle yarışması kapsamında geliştirilmiş olup veri analizi, model eğitimi ve deploy adımlarını içeren tekrar üretilebilir bir yapı sunar.

---

## 🎯 Amaç

Restoran finansal performansını tahmin ederek veri temelli iş analitiği modeli geliştirmek.

---

## 📊 Veri Seti

Restoran konumu, tipi ve operasyonel göstergelerden oluşur.

**revenue → yıllık restoran geliri**

---

## 🧠 Model

Baseline model: **Random Forest Regressor**

- küçük veri setine uygun
- stabil öğrenme
- güçlü referans baseline

---

## ⚙️ Pipeline

1. Data Loading  
2. Exploratory Data Analysis  
3. Feature Engineering  
4. Model Training  
5. Validation  
6. Submission Generation  
7. Model Saving  

---

## Demo

https://huggingface.co/spaces/abmias/restaurant-revenue-KaggleCOM
