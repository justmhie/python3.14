# User Guide

## Installation

### Prerequisites

- Python 3.10 or higher
- uv (package manager)

### Setup

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh  # macOS/Linux
# or
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"  # Windows

# Create virtual environment
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install polars ruff pytest pre-commit mkdocs-material ty

# Install pre-commit hooks
pre-commit install
```

## Usage

### Basic Analysis

```python
from analyzer import load_data, calculate_total_sales, get_top_region

# Load your data
data = load_data("sales_data.csv")

# Calculate sales for a product
laptop_sales = calculate_total_sales(data, "Laptop")
print(f"Laptop sales: ${laptop_sales}")

# Find top performing region
top = get_top_region(data)
print(f"Top region: {top}")
```

### Advanced Analysis

```python
from analyzer import get_sales_summary

# Get complete summary
summary = get_sales_summary(data)
print(summary)
```

## Testing

### Run All Tests

```bash
pytest -v
```

### Run Specific Test

```bash
pytest test_analyzer.py::test_calculate_total_sales -v
```

### Check Code Coverage

```bash
pytest --cov=analyzer --cov-report=html
```

## Code Quality

### Lint and Format

```bash
# Check for issues
ruff check .

# Auto-fix issues
ruff check --fix .

# Format code
ruff format .
```

### Type Check

```bash
ty check analyzer.py
```

### Run All Checks

```bash
pre-commit run --all-files
```

## Development Workflow

1. **Make changes** to code
2. **Write tests** for new functionality
3. **Run checks** locally: `pre-commit run --all-files`
4. **Commit** - hooks run automatically
5. **Push** with confidence!

## Troubleshooting

### Tests Failing

```bash
# Make sure you're in the right directory
cd sales-analyzer-2026

# Ensure virtual environment is activated
source .venv/bin/activate

# Reinstall dependencies
uv pip install polars pytest
```

### Type Errors

```bash
# Run ty to see detailed errors
ty check analyzer.py
```

### Pre-commit Issues

```bash
# Reinstall hooks
pre-commit clean
pre-commit install
pre-commit run --all-files
```
