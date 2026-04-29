"# FastAPI Learning Project

## Today's Tasks (April 29, 2026)

### 01. Introduction - HTTP Methods & Basic Routing
- **GET /** - Returns: `{"Message": "hello from the post route"}`
- **POST /** - Returns: `{"Message": "Hello World"}`
- **PUT /** - Returns: `{"Message":"hello from the put method"}`
- Explored route handlers with async functions
- Learned FastAPI decorators for different HTTP methods
- Experimented with route descriptions and deprecated parameters (commented out)

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn 01.Introduction.main:app --reload

# Or navigate to the directory and run
cd 01.Introduction
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`
- Interactive docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`" 
