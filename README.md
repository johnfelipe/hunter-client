# Hunter.io API Client

A Python client library for interacting with the Hunter.io API, providing a clean and type-safe interface for email discovery and verification.

## Features

- ✨ Clean and intuitive API interface
- 🔍 Domain search to find email addresses associated with a domain
- 📧 Email finder to discover email addresses for specific people
- ✅ Email verifier to validate email addresses
- 🛡️ Full type hints and Pydantic models for type safety
- 🔄 Automatic retry mechanism for failed requests
- 🧪 Comprehensive test coverage
- 📝 Strict code quality standards (mypy, wemake-python-styleguide)

## Installation

```bash
pip install -e .
```

For development:

```bash
pip install -e ".[dev]"
```

## Quick Start

```python
from hunter_client import HunterClient

# Initialize the client
client = HunterClient(api_key="your_api_key_here")

# Search for emails in a domain
domain_result = client.domain_search(
    domain="example.com",
    limit=10,
    type_filter="personal"
)

for email in domain_result.emails:
    print(f"Found: {email.value} ({email.confidence}% confidence)")

# Find a specific person's email
person_email = client.email_finder(
    domain="example.com",
    first_name="John",
    last_name="Doe"
)
print(f"Email: {person_email.email} (Score: {person_email.score})")

# Verify an email address
verification = client.email_verifier("test@example.com")
print(f"Result: {verification.result} (Score: {verification.score})")

# Using context manager
with HunterClient(api_key="your_api_key") as client:
    result = client.domain_search("example.com")
```

## API Methods

### Domain Search

Search for email addresses associated with a domain:

```python
response = client.domain_search(
    domain="example.com",
    limit=50,                          # Max results to return
    offset=0,                          # Pagination offset
    type_filter="personal",            # Filter by email type
    seniority=["senior", "executive"], # Filter by seniority
    department=["it", "sales"]         # Filter by department
)
```

### Email Finder

Find email address for a specific person:

```python
# Using first and last name
response = client.email_finder(
    domain="example.com",
    first_name="John",
    last_name="Doe"
)

# Using full name
response = client.email_finder(
    domain="example.com",
    full_name="John Doe"
)
```

### Email Verifier

Verify if an email address is valid and deliverable:

```python
response = client.email_verifier("john.doe@example.com")

if response.result == "deliverable":
    print(f"Email is valid with {response.score}% confidence")
```

## Error Handling

The client raises `HunterAPIError` for API-related errors:

```python
from hunter_client import HunterClient, HunterAPIError

client = HunterClient(api_key="your_api_key")

try:
    result = client.domain_search("example.com")
except HunterAPIError as e:
    print(f"API Error: {e.message}")
    if e.status_code:
        print(f"Status Code: {e.status_code}")
```

## Development

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/hunter-client.git
cd hunter-client

# Install development dependencies
pip install -e ".[dev]"
```

### Running Tests

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=hunter_client tests/
```

### Code Quality

```bash
# Type checking with mypy
mypy src/

# Linting with flake8 and wemake-python-styleguide
flake8 src/ tests/
```

## Configuration

The project uses `setup.cfg` for all tool configurations including:
- mypy for static type checking
- flake8 with wemake-python-styleguide for code quality
- isort for import sorting
- pytest for testing

## API Key

To use this client, you need a Hunter.io API key. You can get one by:
1. Signing up at [Hunter.io](https://hunter.io)
2. Going to your [API settings](https://hunter.io/api_keys)
3. Copying your API key

## Requirements

- Python 3.10+
- requests
- pydantic
- typing-extensions

## License

MIT License

## Contributing

Contributions are welcome! Please ensure:
1. All tests pass
2. No mypy errors
3. No linting errors from wemake-python-styleguide
4. Code coverage remains high

## Support

For issues or questions, please open an issue on GitHub.
