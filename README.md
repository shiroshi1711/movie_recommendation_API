# Movie Genre Prediction API

A machine learning-powered REST API that predicts a user's preferred movie genre based on their preferences using a Random Forest Classifier.

This project demonstrates an end-to-end machine learning workflow, including data preprocessing, model training, API development with Flask, and Docker containerization.



## Features

- Predicts a user's preferred movie genre
- Random Forest Classifier model
- REST API built with Flask
- JSON request and response
- Dockerized for easy deployment


## Tech Stack

- Python
- Scikit-learn
- Pandas
- NumPy
- Flask
- Docker

## Running Locally

Clone the repository

```bash
git clone https://github.com/shiroshi1711/movie_recommendation_API.git
cd movie_recommendation_API
```

Install the dependencies

```bash
pip install -r requirements.txt
```

Run the API

```bash
python app.py
```

The API will be available at:

```
http://localhost:5000
```



## Docker

Build the Docker image

```bash
docker build -t movie-recommendation-api .
```

Run the container

```bash
docker run -p 5000:5000 movie-recommendation-api
```



##  API Endpoint

### POST `/predict`

Predict a user's preferred movie genre from their preferences on scale of 10.

### Example Request

```json
{
  "action": 9,
  "romance": 1,
  "comedy": 4,
  "scifi": 7,
  "horror": 2
}
```

### Example Response

```json
{
    "confidence" : 0.53,
  "predicted_genre": "Action"
}
```


### Author

Novia F Malia


Developed as part of a Machine Learning portfolio project.