# Task 4: Feature Encoding & Scaling

**AI & ML Internship – Elevate Labs (MSME, Govt. of India)**

---

## 📌 Objective

The objective of this task is to prepare raw data for machine learning models by:

* Encoding categorical features
* Scaling numerical features
* Creating a fully numeric, model-ready dataset

---

## 📊 Dataset Used

**Adult Income Dataset (UCI Machine Learning Repository)**

**Dataset Link:**
[https://archive.ics.uci.edu/ml/datasets/adult](https://archive.ics.uci.edu/ml/datasets/adult)

**Raw CSV Source:**
[https://raw.githubusercontent.com/datasets/adult/master/adult.csv](https://raw.githubusercontent.com/datasets/adult/master/adult.csv)

---

## 📁 Project Structure

```
Task-4-Feature-Encoding-Scaling/
│
├── dataset/
│   └── adult.csv
│
├── outputs/
│   └── adult_processed.csv
│
├── src/
│   └── feature_encoding_scaling.py
│
├── .gitignore
└── README.md
```

---

## ⚙️ Technologies Used

* Python 3.11
* Pandas
* NumPy
* Scikit-learn

---

## 🧠 Processing Steps

### 1️⃣ Data Loading

* Loaded Adult Income dataset using pandas.

### 2️⃣ Feature Identification

* **Categorical features:**

  ```
  workclass, education, marital_status, occupation,
  relationship, race, sex, native_country, income
  ```

* **Numerical features:**

  ```
  age, fnlwgt, education_num,
  capital_gain, capital_loss, hours_per_week
  ```

---

### 3️⃣ Feature Encoding

* Applied **Label Encoding** on all categorical columns.
* Converted non-numeric data into machine-readable integers.

---

### 4️⃣ Feature Scaling

* Applied **StandardScaler** on numerical features.
* Resulting features have:

  * Mean ≈ 0
  * Standard deviation ≈ 1

---

### 5️⃣ Output Generation

* Final processed dataset saved as:

```
outputs/adult_processed.csv
```

---

## ✅ Final Output

* Fully numerical dataset
* No categorical values remaining
* Ready for:

  * Classification models
  * Regression models
  * Feature selection
  * Model training pipelines

---

## ▶️ How to Run

```bash
pip install pandas numpy scikit-learn
python src/feature_encoding_scaling.py
```

---

## 📌 Result

```
✅ Feature encoding and scaling completed successfully.
✅ Processed dataset saved in outputs/adult_processed.csv
```

---

## 📎 Internship Submission Link

[https://github.com/SRIJADUTTA77/Task-4-Feature-Encoding-Scaling](https://github.com/SRIJADUTTA77/Task-4-Feature-Encoding-Scaling)
