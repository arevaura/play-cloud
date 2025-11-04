# Fibonacci API Service

A RESTful API service that calculates Fibonacci numbers using both recursive and iterative approaches. Built with Python and Flask.

## Features

- Calculate Fibonacci numbers using:
  - Recursive algorithm
  - Iterative algorithm
- RESTful API endpoints
- Input validation
- Comprehensive test coverage
- Docker support

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Git (for version control)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/play-cloud.git
   cd play-cloud
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the development server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Get API Information
- `GET /` - Returns API information and available endpoints

### Calculate Fibonacci Numbers
- `GET /api/fib/recursive/<n>` - Calculate Fibonacci number using recursive method
- `GET /api/fib/iterative/<n>` - Calculate Fibonacci number using iterative method

#### Example Requests
```bash
# Get the 10th Fibonacci number using recursive method
curl http://localhost:5000/api/fib/recursive/10

# Get the 10th Fibonacci number using iterative method
curl http://localhost:5000/api/fib/iterative/10
```

#### Example Response
```json
{
    "position": 10,
    "value": 55,
    "method": "recursive"
}
```

## Running Tests

Run all tests:
```bash
python -m unittest discover -s tests -v
```

Run a specific test file:
```bash
python -m unittest tests/test_fib_service.py -v
python -m unittest tests/test_fib_api.py -v
```

Run a specific test case:
```bash
python -m unittest tests.test_fib_service.TestFibonacciService.test_fib_recursive_base_cases -v
```

## Project Structure

```
play-cloud/
├── app.py                # Main application entry point
├── requirements.txt      # Project dependencies
├── .gitignore           # Git ignore file
├── README.md            # This file
├── services/            # Service layer
│   └── fib_service.py   # Fibonacci service implementation
├── controllers/         # API controllers
│   └── fib_controller.py # Fibonacci API endpoints
└── tests/               # Test files
    ├── __init__.py
    ├── test_fib_service.py  # Unit tests for fib_service
    └── test_fib_api.py      # API endpoint tests
```

## Error Handling

The API returns appropriate HTTP status codes and error messages in JSON format:

- `400 Bad Request`: Invalid input (e.g., negative numbers)
- `404 Not Found`: Non-existent endpoint
- `500 Internal Server Error`: Server-side error

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Testing with [pytest](https://docs.pytest.org/)
- [Python](https://www.python.org/) programming language