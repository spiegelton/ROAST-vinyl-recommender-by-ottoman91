# Vinyl Recommender App



Welcome to the **Vinyl Recommender App**! This project helps vinyl collectors quickly decide whether to purchase a specific record based on their current collection, personal music tastes, and metadata from [Discogs](https://www.discogs.com/).



---



## Table of Contents



1. [Introduction](#introduction)

2. [Features](#features)

3. [Project Structure](#project-structure)

4. [Installation & Setup](#installation--setup)

5. [Usage](#usage)

6. [Future Improvements](#future-improvements)

7. [Contributing](#contributing)

8. [License](#license)



---



## Introduction



**Why build this?**

As a vinyl enthusiast, it’s tough to keep track of every record you own and figure out which new releases align with your taste. This app taps into Discogs data to quickly show you whether a vinyl is worth adding to your collection (and why).



**How does it work?**

1. It syncs data from your Discogs collection and stores it locally.

2. When you find a new vinyl, simply enter the record name.

3. The system checks for similarity to your current collection and returns a recommendation—e.g., **“Buy”** or **“Not Recommended”**, with a brief reason.



---



## Features



-  **Discogs Integration**

Connect to the Discogs API and fetch relevant metadata (artist, genre, year, etc.) about records.



-  **Recommendation Engine**

A simple yet effective content-based filtering approach that uses metadata or embeddings to suggest whether you’ll like a given record.



-  **FastAPI Backend**

A clean RESTful API built with Python’s **FastAPI**.



-  **React/Next.js Frontend (Planned)**

A user-friendly UI to enter a record’s name and see recommendations in real-time.



---



## Project Structure



Below is an overview of the folder layout, with a description of each major component:



vinyl-recommender/

├── backend/

│ ├── main.py

│ ├── api/

│ │ ├── __init__.py

│ │ └── recommend.py

│ ├── services/

│ │ ├── recommend.py

│ │ └── discogs_api.py

│ ├── db/

│ │ ├── database.py

│ │ ├── models.py

│ │ └── queries.py

│ ├── tests/

│ │ ├── test_recommend.py

│ │ └── test_user.py

│ ├── requirements.txt

│ └── Dockerfile

├── frontend/

│ ├── pages/

│ ├── components/

│ ├── api/

│ ├── styles/

│ └── package.json

├── data/

│ ├── fetch_discogs.py

│ ├── preprocess.py

│ └── embeddings.py

├── scripts/

│ ├── setup_db.py

│ └── test_run.py

├── docker/

│ ├── backend.Dockerfile

│ ├── frontend.Dockerfile

│ └── docker-compose.yml

├── .env

├── .gitignore

└── README.md




### `backend/`

-  **`main.py`** – Entry point for the FastAPI application.

-  **`api/`** – Houses the API endpoints (e.g., `/recommend`) grouped by functionality.

-  **`services/`** – Core business logic, including recommendation algorithms and Discogs API wrappers.

-  **`db/`** – Database configuration and models. Integrates with PostgreSQL (or other DBs).

-  **`tests/`** – Contains unit tests and endpoint tests using `pytest`.

-  **`requirements.txt`** – Python dependencies for the backend.

-  **`Dockerfile`** – Docker build instructions for containerizing the backend.



### `frontend/`

-  **`pages/`** – Next.js page components (routes).

-  **`components/`** – Reusable UI components (e.g., search bars, recommendation cards).

-  **`api/`** – Frontend-specific API calls to interact with the FastAPI backend.

-  **`styles/`** – Global or modular CSS/Tailwind styling.

-  **`package.json`** – Node.js dependencies for the frontend.



### `data/`

-  **`fetch_discogs.py`** – Scripts to pull data from the Discogs API or process data dumps.

-  **`preprocess.py`** – Data cleaning and transformation steps.

-  **`embeddings.py`** – Optional: script for creating and managing embeddings (if you use NLP or advanced similarity).



### `scripts/`

-  **`setup_db.py`** – Script to initialize or migrate the local database.

-  **`test_run.py`** – Utility for running smoke tests or other scripted tasks.



### `docker/`

-  **`backend.Dockerfile`** / **`frontend.Dockerfile`** – Docker build instructions for each service.

-  **`docker-compose.yml`** – Manages multi-service containers (e.g., Postgres, backend, and frontend together).



### `.env`

- Environment variables for database credentials, Discogs API keys, and other secrets (avoid committing sensitive info).



---



## Installation & Setup



### 1.  Clone the Repository

```bash

git clone https://github.com/YourUsername/vinyl-recommender.git

cd vinyl-recommender
```



### 2. Backend Setup



- Navigate to `backend/`.

- Create a virtual environment and install dependencies:


```
python -m venv venv

source venv/bin/activate # or venv\Scripts\activate on Windows

pip install -r requirements.txt
```


- Set environment variables in `.env` (e.g., `DATABASE_URL`, `DISCOGS_API_KEY`).



### 3. Database



- For local development, ensure you have PostgreSQL running.

- Create your database and update `DATABASE_URL` in your `.env` file accordingly.



### 4. Run the FastAPI Server


```
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```


Then visit [http://localhost:8000/ping](http://localhost:8000/ping) to see a simple health check response.



### 5. (Optional) Frontend Setup



- Navigate to `frontend/`.

- Install Node packages:


```
npm install
```
# or

yarn install



- Start the dev server:


```
npm run dev
```


Then access the frontend at [http://localhost:3000](http://localhost:3000).



---



## Usage



-  **Sync Your Collection**

(Planned) Use a script in `data/` or an API endpoint to fetch your Discogs collection into the local DB.



-  **Get a Recommendation**

Send a `POST` request to `/api/recommend` with JSON:


```
{

"record_name": "Abbey Road"

}
```


The app returns a JSON response indicating whether you should buy it or not.



-  **Testing**

Run unit tests with:


```
pytest backend/tests
```


---



## Future Improvements



1.  **Advanced ML/Embeddings**

Integrate embeddings (e.g., `pgvector`) for deeper similarity searches.



2.  **User Auth & Profiles**

Allow multiple user accounts, each with their own collection.



3.  **Full Discogs Data**

Optionally import larger chunks of the Discogs database for more comprehensive coverage.



4.  **Refined Frontend**

A polished UI with search, filtering, and real-time recommendations.



5.  **Deployment**

Migrate the database to a managed cloud service (AWS RDS, Supabase, etc.) and deploy the app for production use.



---



## Contributing



Contributions are welcome! Feel free to open an issue or submit a pull request. For major changes, please discuss them first to ensure they align with the project’s direction.



---



## License



[MIT License](LICENSE) – You’re free to use, modify, and distribute this project. Please provide credit to the original repository when sharing.
