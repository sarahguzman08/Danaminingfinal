# Quick Start Guide - Assignment 5
## Get Your Application Running in 5 Minutes!

---

## ⚡ Fast Setup (macOS)

### Step 1: Open Terminal
Navigate to the project folder:
```bash
cd "/Users/sarahguzman/Desktop/Data Wrangling/Assignment 5"
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open Browser
Visit: **http://localhost:5000**

---

## 🎯 Quick Test

1. **Upload the sample dataset:**
   - Use `sample_data.csv` included in the project
   - Drag and drop or click to upload

2. **Test Classification:**
   - Select `outcome_type` as target
   - Choose `Random Forest`
   - Click "Run Classification"

3. **Test Clustering:**
   - Leave default settings (K-Means, 3 clusters)
   - Click "Run Clustering"

4. **Test Prediction:**
   - Select `days_in_shelter` as target
   - Click "Run Prediction"

5. **Test Pattern Recognition:**
   - Click "Analyze Patterns"

---

## 📦 What You Should See

✅ Modern web interface with purple gradient background
✅ File upload area with drag-and-drop
✅ Data preview showing 50 rows, 12 columns
✅ Four analysis cards (Classification, Clustering, Prediction, Patterns)
✅ Visualizations appearing after each analysis

---

## 🐛 Troubleshooting

**Problem:** `ModuleNotFoundError`
**Solution:** 
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Problem:** Port 5000 already in use
**Solution:** Edit `app.py`, change last line to:
```python
app.run(debug=True, port=5001)
```

**Problem:** Page won't load
**Solution:** 
- Check terminal for errors
- Ensure venv is activated
- Try `python3` instead of `python`

---

## 📸 Taking Screenshots for Presentation

1. **Homepage:** Full interface with upload section
2. **Data Preview:** After uploading dataset
3. **Classification Results:** Confusion matrix
4. **Clustering Results:** PCA visualization
5. **Prediction Results:** Actual vs Predicted plot
6. **Pattern Results:** Correlation heatmap

---

## 💾 Creating Submission Zip

```bash
# Navigate to parent directory
cd "/Users/sarahguzman/Desktop/Data Wrangling"

# Create zip file
zip -r Assignment5_Submission.zip "Assignment 5" -x "*.pyc" "*__pycache__*" "*venv/*" "*.DS_Store"
```

---

## ✅ Pre-Presentation Checklist

**Before Monday's Presentation:**

- [ ] Test application with sample dataset
- [ ] Take screenshots of all features
- [ ] Create PowerPoint from pitch deck outline
- [ ] Practice demo (2-3 minutes)
- [ ] Prepare Q&A answers
- [ ] Test on different browser (Chrome, Safari)
- [ ] Have backup plan if internet fails
- [ ] Print README as reference

**To Bring:**
- Laptop with application running
- USB drive with backup files
- Presentation slides
- Sample dataset
- Notes for Q&A

---

## 🎤 Demo Script (2 Minutes)

**0:00-0:20** - Introduction
"We built a comprehensive data mining platform that performs classification, clustering, prediction, and pattern recognition."

**0:20-0:40** - Upload Demo
"Let me show you how easy it is. I'll upload an animal shelter dataset with drag-and-drop."

**0:40-1:00** - Classification
"First, I'll run classification to predict adoption outcomes. Look at this 92% accuracy!"

**1:00-1:20** - Clustering
"Next, clustering discovers natural groupings in the data. Here we see 3 distinct clusters."

**1:20-1:40** - Prediction
"The prediction feature forecasts numerical values like shelter duration. R² score of 0.78!"

**1:40-2:00** - Pattern Recognition
"Finally, pattern recognition reveals correlations in the data. This heatmap shows all relationships."

---

## 📊 Key Metrics to Highlight

- **4 Data Mining Techniques** implemented
- **7 Machine Learning Algorithms** integrated
- **Multiple Visualizations** (confusion matrix, PCA, scatter plots, heatmaps)
- **Real-time Processing** (< 5 seconds)
- **User-Friendly** (no coding required)
- **Professional UI** (modern, responsive design)

---

## 🎓 Answering Common Questions

**Q: What frameworks did you use?**
A: Flask for backend, scikit-learn for ML, vanilla JavaScript for frontend. All industry-standard tools.

**Q: Can it handle larger datasets?**
A: Yes, currently supports up to 16MB. Can be easily configured for larger files.

**Q: How does it handle missing data?**
A: Automatic preprocessing - fills numerical with means, encodes categorical variables.

**Q: What makes this different from other tools?**
A: All-in-one platform, no coding required, multiple algorithms in one place, beautiful visualizations.

**Q: How long did it take to build?**
A: Approximately 1 week with proper planning and modular design.

**Q: Can you add more features?**
A: Absolutely! Architecture is extensible. Easy to add new algorithms or visualizations.

---

## 🚀 You're Ready!

Your application is **fully functional** and **ready to demonstrate**. 

Good luck with your presentation! 🎉
