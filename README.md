# Breast Cancer Classification

A machine learning application that predicts whether a breast tumor is benign or malignant using a Support Vector Machine (SVM) classifier.

## Overview

This project uses the Wisconsin Breast Cancer dataset from scikit-learn to train an SVM model that can classify breast tumors. The application features a Streamlit web interface for easy predictions based on input features.

## Features

- Trained on the popular Wisconsin Breast Cancer dataset
- Uses only 5 key features for efficient prediction
- Clean and intuitive web interface
- SVM classifier with linear kernel for high accuracy

## Dataset

The model uses the first 5 features from the Wisconsin Breast Cancer dataset:
- Mean Radius
- Mean Texture
- Mean Perimeter
- Mean Area
- Mean Smoothness

## Installation

1. Clone this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Train the model:
```bash
python Breast_cancer_train.py
```

This will create a `breast_cancer_model.pkl` file containing the trained model.

2. Run the web application:
```bash
streamlit run app.py
```

3. Enter the 5 feature values in the web interface and click "Predict" to get the classification result.

## Model Details

- Algorithm: Support Vector Machine (SVM)
- Kernel: Linear
- Training Data: Wisconsin Breast Cancer dataset
- Features Used: 5 most important features

## Files

- `Breast_cancer_train.py`: Contains the model training code
- `app.py`: Streamlit web application
- `requirements.txt`: Project dependencies
- `breast_cancer_model.pkl`: Trained model file (generated after training)

## Output

The model predicts whether a tumor is:
- ✅ Benign Tumor (non-cancerous)
- ⚠️ Malignant Tumor (cancerous)

## Contributing

Feel free to fork this repository and submit pull requests for improvements.

## License

This project is open source and available under the MIT License.