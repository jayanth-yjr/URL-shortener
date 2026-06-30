# URL Shortener

A lightweight and fast **URL Shortener API** built with **FastAPI** and **Uvicorn**. It allows users to create shortened URLs and automatically redirects visitors to the original destination.

---

## Prerequisites

Before running the project, make sure you have:

- Python 3.9 or later
- pip (Python package manager)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/jayanth-yjr/URL-shortener.git
cd URL-shortener
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**macOS/Linux**

```bash
source venv/bin/activate
```

**Windows (Command Prompt)**

```cmd
venv\Scripts\activate
```

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI development server using Uvicorn:

```bash
uvicorn main:app --reload
```

The `--reload` flag automatically reloads the server whenever you make changes to the source code.

After the server starts successfully, you should see output similar to:

```text
Uvicorn running on http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically provides interactive API documentation.

Open your browser and visit:

**Swagger UI**

```text
http://localhost:8000/docs
```

(Optional)

**ReDoc**

```text
http://localhost:8000/redoc
```

---

## How to Use

### Step 1: Create a Short URL

1. Open **http://localhost:8000/docs**
2. Locate the **POST** endpoint (for example, `/shorten` or `/` depending on your implementation).
3. Click **Try it out**.
4. Enter the long URL in the request body.
5. Click **Execute**.
6. The API returns a JSON response containing the generated short URL or unique short code.

Example response:

```json
{
  "short_url": "http://localhost:8000/abc123"
}
```

---

### Step 2: Open the Short URL

Copy the generated short URL and open it in your browser.

Example:

```text
http://localhost:8000/abc123
```

The application will:

1. Look up the short code.
2. Find the original URL.
3. Redirect you automatically to the destination website.
