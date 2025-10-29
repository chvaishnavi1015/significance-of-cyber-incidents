# from flask import Flask, request, jsonify, render_template
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.preprocessing import OneHotEncoder, StandardScaler
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# import pandas as pd
# import pickle

# app = Flask(__name__)

# # Assuming df is your DataFrame
# df = pd.read_csv('cybersecurity_attacks.csv')  # Replace 'your_dataset.csv' with the actual file path

# categorical_features = ['Protocol', 'Packet Type', 'Traffic Type', 'Malware Indicators',
#                          'Attack Type', 'Attack Signature', 'Action Taken', 'Network Segment', 'Alerts/Warnings']

# numerical_features = ['Packet Length', 'Anomaly Scores']  # Including Anomaly Scores as a feature for input

# categorical_transformer = Pipeline(steps=[
#     ('onehot', OneHotEncoder(handle_unknown='ignore'))
# ])

# numerical_transformer = Pipeline(steps=[
#     ('scaler', StandardScaler())
# ])

# preprocessor = ColumnTransformer(
#     transformers=[
#         ('cat', categorical_transformer, categorical_features),
#         ('num', numerical_transformer, numerical_features)
#     ])

# pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('model', RandomForestClassifier(n_estimators=100))])

# # Assuming df is your DataFrame
# X = df[categorical_features + numerical_features]
# y = df['Severity Level']

# # Splitting the dataset
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42, stratify=y)

# # Training the pipeline
# pipeline.fit(X_train, y_train)

# # Pickle the pipeline
# pickle.dump(pipeline, open("RF.pkl", "wb"))

# @app.route('/predict', methods=['POST'])
# # def predict():
# #     user_input_data = request.get_json()

# #     # Convert the user input into a DataFrame
# #     user_df = pd.DataFrame([user_input_data])

# #     # Make the prediction using the pipeline
# #     predicted_severity_level = pipeline.predict(user_df)

# #     return jsonify({'predicted_severity_level': predicted_severity_level[0]})
# def predict():
#     # if 'username' not in session:
#     #     return redirect(url_for('login'))
#     if request.method == 'POST':
#         user_input_data = request.form

#         # Convert the user input into a DataFrame
#         user_df = pd.DataFrame([user_input_data])

#         # Load the pickled pipeline
#         loaded_pipeline = pickle.load(open("RF.pkl", "rb"))

#         # Make the prediction using the loaded pipeline
#         predicted_severity_level = loaded_pipeline.predict(user_df)

#         return render_template('prediction.html', predicted_severity_level=predicted_severity_level[0])
#     return render_template('predict.html')
# if __name__ == '__main__':
#     app.run()

# from flask import Flask, render_template, request, redirect, url_for, session
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.preprocessing import OneHotEncoder, StandardScaler
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# import pandas as pd
# import pickle

# app = Flask(__name__)
# app.secret_key = 'your_secret_key'  # Change this to a secure secret key

# # Load your dataset
# df = pd.read_csv('cybersecurity_attacks.csv')  # Replace 'cybersecurity_attacks.csv' with the actual file path

# # Define the features and pipeline
# categorical_features = ['Protocol', 'Packet Type', 'Traffic Type', 'Malware Indicators',
#                          'Attack Type', 'Attack Signature', 'Action Taken', 'Network Segment', 'Alerts/Warnings']

# numerical_features = ['Packet Length', 'Anomaly Scores']  # Including Anomaly Scores as a feature for input

# categorical_transformer = Pipeline(steps=[
#     ('onehot', OneHotEncoder(handle_unknown='ignore'))
# ])

# numerical_transformer = Pipeline(steps=[
#     ('scaler', StandardScaler())
# ])

# preprocessor = ColumnTransformer(
#     transformers=[
#         ('cat', categorical_transformer, categorical_features),
#         ('num', numerical_transformer, numerical_features)
#     ])

# pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('model', RandomForestClassifier(n_estimators=100))])

# # Assuming df is your DataFrame
# X = df[categorical_features + numerical_features]
# y = df['Severity Level']

# # Splitting the dataset
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42, stratify=y)

# # Training the pipeline
# pipeline.fit(X_train, y_train)

# # Pickle the pipeline
# pickle.dump(pipeline, open("RF.pkl", "wb"))

# @app.route('/')
# def home():
#     if 'username' in session:
#         return render_template('home.html', username=session['username'])
#     return redirect(url_for('login'))

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     valid_username = "user123"
#     valid_password = "password123"

#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")

#         if username == valid_username and password == valid_password:
#             # Successful login
#             session['username'] = username
#             return redirect(url_for("home"))
#         else:
#             # Invalid credentials
#             return render_template("login.html", message="Invalid credentials. Please try again.")

#     return render_template("login.html", message="")

# @app.route('/logout')
# def logout():
#     session.pop('username', None)
#     return redirect(url_for('login'))

# @app.route('/predict', methods=['GET', 'POST'])
# def predict():
#     if 'username' not in session:
#         return redirect(url_for('login'))
#     if request.method == 'POST':
#         user_input_data = request.form

#         # Convert the user input into a DataFrame
#         user_df = pd.DataFrame([user_input_data])

#         # Load the pickled pipeline
#         loaded_pipeline = pickle.load(open("RF.pkl", "rb"))

#         # Make the prediction using the loaded pipeline
#         predicted_severity_level = loaded_pipeline.predict(user_df)

#         return render_template('prediction.html', predicted_severity_level=predicted_severity_level[0])
#     return render_template('predict.html')

# if __name__ == '__main__':
#     app.run()

# ------------------------------------
from flask import Flask, render_template, request, redirect, url_for, session
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pandas as pd
import pickle

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this to a secure secret key

# Load your dataset
df = pd.read_csv('cybersecurity_attacks.csv')  # Replace 'cybersecurity_attacks.csv' with the actual file path

# Define the features and pipeline
categorical_features = ['Protocol', 'Packet Type', 'Traffic Type', 'Malware Indicators',
                         'Attack Type', 'Attack Signature', 'Action Taken', 'Network Segment', 'Alerts/Warnings']

numerical_features = ['Packet Length', 'Anomaly Scores']  # Including Anomaly Scores as a feature for input

categorical_transformer = Pipeline(steps=[
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

numerical_transformer = Pipeline(steps=[
    ('scaler', StandardScaler())
])

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', categorical_transformer, categorical_features),
        ('num', numerical_transformer, numerical_features)
    ])

pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('model', RandomForestClassifier(n_estimators=100))])

# Assuming df is your DataFrame
X = df[categorical_features + numerical_features]
y = df['Severity Level']

# Splitting the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42, stratify=y)

# Training the pipeline
pipeline.fit(X_train, y_train)

# Pickle the pipeline
pickle.dump(pipeline, open("RF.pkl", "wb"))

# Load the pickled pipeline
loaded_pipeline = pickle.load(open("RF.pkl", "rb"))

@app.route('/')
def home():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    valid_username = "user123"
    valid_password = "password123"

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == valid_username and password == valid_password:
            # Successful login
            session['username'] = username
            return redirect(url_for("home"))
        else:
            # Invalid credentials
            return render_template("login.html", message="Invalid credentials. Please try again.")

    return render_template("login.html", message="")

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'username' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        user_input_data = request.form

        # Ensure that all required features are present
        if set(user_input_data.keys()) != set(categorical_features + numerical_features):
            return render_template('predict.html', message="Missing features in the input form.")

        # Convert the user input into a DataFrame
        user_df = pd.DataFrame([user_input_data])

        try:
            # Make the prediction using the loaded pipeline
            predicted_severity_level = loaded_pipeline.predict(user_df)
            return render_template('predict.html', predicted_severity_level=predicted_severity_level[0])
        except Exception as e:
            return render_template('predict.html', message="An error occurred during prediction. Please try again.")

    return render_template('predict.html')

# @app.route('/prediction')
# def prediction():
#     predicted_severity_level = loaded_pipeline.predict(user_df)
#     return render_template('prediction.html',  predicted_severity_level=predicted_severity_level[0])


if __name__ == '__main__':
    app.run()
