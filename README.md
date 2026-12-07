# Sentiment Analysis API

A REST API for text sentiment classification, built with **FastAPI** and **Hugging Face Transformers**. The API accepts a text string and returns the predicted sentiment label and model confidence score.

## Project overview

The application loads a pretrained sentiment-analysis pipeline when `main.py` is imported. It exposes two HTTP endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Returns a welcome message and can be used as a basic health check. |
| `POST` | `/predict` | Classifies the sentiment of the submitted text. |

The prediction response contains:
- `text`: the input text;
- `label`: the model's predicted sentiment label (for example, `POSITIVE` or `NEGATIVE`);
- `score`: the model confidence score returned by the Transformers pipeline.

## Technology stack

- **FastAPI** – HTTP API framework.
- **Hugging Face Transformers** – sentiment-analysis pipeline.
- **PyTorch** – deep-learning backend used by the model pipeline.
- **Pydantic** – request-body validation.
- **Uvicorn** – ASGI development server.
- **Pytest** and **HTTPX** – API tests and test client support.

## Project structure

```text
.
├── main.py
├── requirements.txt
├── test_main.py
└── README.md
```

## Requirements

- Python 3.10+ recommended.
- Internet access on the first run so Transformers can download the pretrained model if it is not already cached.
- Sufficient memory for the model and its dependencies.

The dependency list is maintained in `requirements.txt`.

## Installation

1. Clone the repository or place the project files in one directory.
2. Create and activate a virtual environment:

   **Windows (PowerShell)**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the API

Start the development server from the directory containing `main.py`:

```bash
uvicorn main:app --reload
```

Then open:
- API root: http://127.0.0.1:8000/
- Interactive Swagger documentation: http://127.0.0.1:8000/docs
- Alternative ReDoc documentation: http://127.0.0.1:8000/redoc

The first startup may take longer because `pipeline("sentiment-analysis")` loads the pretrained model and may download it.

## API usage

### 1. Health-check endpoint

**Request**

```http
GET /
```

**Example response**

```json
{
  "message": "Welcome to the Sentiment Analysis API"
}
```

### 2. Sentiment prediction endpoint

**Request**

```http
POST /predict
Content-Type: application/json
```

**Request body**

```json
{
  "text": "I love this API, it is amazing!"
}
```

**Example response shape**

```json
{
  "text": "I love this API, it is amazing!",
  "label": "POSITIVE",
  "score": 0.99
}
```

The numerical score above is illustrative. The actual score is produced by the loaded model and can vary.

A negative example request:

```json
{
  "text": "This is the worst thing ever."
}
```

The model is expected to return a negative sentiment label for this test sentence.

## Running tests

Run the test suite from the project directory:

```bash
pytest -v
```

`test_main.py` contains three tests:

1. `test_read_root` checks that `GET /` returns HTTP 200 and the expected welcome message.
2. `test_predict_positive` sends a positive example and checks for the `POSITIVE` label.
3. `test_predict_negative` sends a negative example and checks for the `NEGATIVE` label.

**Important:** importing `main.py` initializes the Transformers pipeline. Therefore, the tests may also need access to the pretrained model on the first run, unless the model is already cached locally.

## Implementation notes and limitations

- The submitted implementation uses `pipeline("sentiment-analysis")` without specifying a model identifier. The actual pretrained model is therefore selected by the installed Transformers version's default for this task.
- The API currently performs inference directly inside the request handler.
- The submitted tests cover the root endpoint and one positive and one negative example. They do not currently cover empty text, malformed JSON, very long input, concurrent load, or model-loading failures.
- The prediction score is a model confidence score; it should not automatically be interpreted as a calibrated probability.
- The implementation is a minimal demonstration. Authentication, rate limiting, structured logging, deployment configuration, and production monitoring are not included in the submitted files.

## Possible future improvements

- Configure an explicit model identifier and document its training data and license.
- Add input-length and empty-text validation.
- Move model loading into a FastAPI lifespan handler and provide clearer startup error handling.
- Add tests for invalid input and service failure scenarios.
- Add containerization, CI automation, and production monitoring.

## Files

- `main.py` – FastAPI application and sentiment prediction endpoint.
- `requirements.txt` – Python dependencies.
- `test_main.py` – automated API tests.
