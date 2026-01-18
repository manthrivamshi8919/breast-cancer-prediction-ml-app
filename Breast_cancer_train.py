from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
import pickle

# Load dataset from sklearn
data = load_breast_cancer()

# Select only 5 important features (first 5 columns)
X = data.data[:, :5]
y = data.target

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train SVM model
model = SVC(kernel='linear')
model.fit(X_train, y_train)

# Save model
with open("breast_cancer_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("✅ Breast Cancer model trained using sklearn dataset")
