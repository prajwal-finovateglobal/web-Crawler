# Web Crawler API

A FastAPI-based web crawler service using browser-use for intelligent web crawling and automation.

## Prerequisites

- Python 3.10+ (see `.python-version` for required version)
- uv (Python package manager, see below for installation)
- pip (Python package installer)

## Installation

### 1. Install uv (Package Manager)

If uv is not installed, you can install it using pip:

```bash
pip install uv
```

**Alternative installation methods:**

- **Official installer (recommended):**

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **Using pip (if you prefer):**

  ```bash
  pip install uv
  ```

- **Using pipx:**
  ```bash
  pipx install uv
  ```

### 2. Project Setup

After installing uv, follow these steps:

```bash
# 1. Initialize project (if starting from scratch)
# Note: Skip this if project already exists
uv init

# 2. Create virtual environment with Python 3.11
# (Note: Project requires Python 3.11, not 3.10)
uv venv --python 3.10

# 3. Activate virtual environment (optional, uv run handles this)
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate

# 4. Install dependencies from uv.lock (or pyproject.toml)
uv sync

# 5. Install browser-use CLI tools
uvx browser-use install

# 6. Run the application
uv run python main.py
```

**Quick Start (without manual venv activation):**

```bash
uv sync                    # Installs dependencies and creates venv automatically
uvx browser-use install    # Install browser-use CLI tools
uv run python main.py      # Run the application
```

## API Documentation

### Base URL

- **Local:** `http://localhost:8000`

### Endpoints

#### 1. Health Check

**GET** `/`

Returns the API status.

**Response:**

```json
{
  "message": "Web Crawler API is running"
}
```

**Example:**

```bash
curl http://localhost:8000/
```

#### 2. Web Crawler

**POST** `/browser`

Executes a web crawling task.

**Request Body:**

```json
{
  "task": "Go to google.com and tell me what the page title is",
  "headless": true
}
```

**Parameters:**

- `task` (string, required): The web crawling task description
- `headless` (boolean, optional): Run browser in headless mode (default: `true`)

**Response:**

```json
{
  "result": "The page title for google.com is 'Google'",
  "usage": {
    "total_prompt_tokens": 2392,
    "total_completion_tokens": 117,
    "total_tokens": 2509,
    "total_cost": 0.0,
    "entry_count": 1,
    "by_model": {
      "bu-1-0": {
        "model": "bu-1-0",
        "prompt_tokens": 2392,
        "completion_tokens": 117,
        "total_tokens": 2509,
        "cost": 0.0,
        "invocations": 1,
        "average_tokens_per_invocation": 2509.0
      }
    }
  }
}
```

**Example:**

```bash
curl -X POST http://localhost:8000/browser \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Go to google.com and tell me what the page title is",
    "headless": true
  }'
```

**Python Example:**

```python
import requests

response = requests.post(
    "http://localhost:8000/browser",
    json={
        "task": "Go to google.com and tell me what the page title is",
        "headless": True
    }
)
print(response.json())
```

### Interactive API Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Accessing the API

### Local Access

1. **Start the server:**

   ```bash
   uv run python main.py
   ```

2. **Access from same machine:**

   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs

## Environment Variables

Create a `.env` file in the project root:

```env
BROWSER_USE_API_KEY=your_api_key_here
BROWSER_USE_MODEL=bu-1-0
```

**Required:**

- `BROWSER_USE_API_KEY`: Your Browser Use API key (required for cloud features)

**Optional:**

- `BROWSER_USE_MODEL`: Model to use (default: `bu-1-0`)

## Common Commands

```bash
# Install dependencies
uv sync

# Install browser-use CLI tools
uvx browser-use install

# Run the application
uv run python main.py

# Run with auto-reload (development)
uv run uvicorn main:app --reload

# Add a new dependency
uv add package-name

# Remove a dependency
uv remove package-name

# Update lock file
uv lock
```

## Testing the API

Use the included test script:

```bash
uv run python test_api.py
```

Or test manually:

```bash
# Test health endpoint
curl http://localhost:8000/

# Test web crawler
curl -X POST http://localhost:8000/browser \
  -H "Content-Type: application/json" \
  -d '{"task": "Go to google.com", "headless": true}'
```

### Missing Dependencies

```bash
uv sync  # Reinstall all dependencies
```

### Browser Issues

- Ensure Chrome/Chromium is installed for web crawling
- Check `headless` parameter if browser doesn't start
- Verify `BROWSER_USE_API_KEY` is set correctly
