from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
import pandas as pd
import pickle

data = pd.read_csv("movie.csv")

df = pd.DataFrame(data)

X = df[["action", "romance", "comedy", "scifi", "horror"]]
y = df["genre"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))
print(f"Model Acuracy score: {accuracy * 100:.1f}%")

try:
    with open ("movie_model.pkl", "wb") as f:
        pickle.dump(model, f)
        print("Model saved!")
except Exception as e:
    print(f"Failed saving the model : {e}")