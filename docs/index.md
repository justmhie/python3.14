# Sales Analyzer 2026 🚀

Welcome to the **fastest** and most modern sales data analyzer!

## Features

✨ **Built with the 2026 Python Stack:**

- ⚡ **Polars** - 10x faster data processing than pandas
- 🔧 **Ruff** - Lightning-fast linting and formatting
- 👻 **ty** - Blazing-fast type checking
- 🧪 **pytest** - Comprehensive test coverage
- 🤖 **pre-commit** - Automated quality checks
- 📦 **uv** - Super-fast package management
- 📚 **MkDocs Material** - Beautiful documentation

## Quick Start

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd sales-analyzer-2026

# Create virtual environment with uv
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install polars ruff pytest pre-commit mkdocs-material ty
```

### Run Analysis

```bash
python analyzer.py
```

### Run Tests

```bash
pytest -v
```

## Example Output

```
📊 Loading sales data...
✅ Loaded 16 rows

💻 Total Laptop sales: $4,730
🏆 Top performing region: North

📈 Sales Summary by Product:
shape: (4, 4)
┌──────────┬─────────────┬───────────┬──────────────────┐
│ product  ┆ total_sales ┆ avg_sales ┆ num_transactions │
│ ---      ┆ ---         ┆ ---       ┆ ---              │
│ str      ┆ i64         ┆ f64       ┆ u32              │
╞══════════╪═════════════╪═══════════╪══════════════════╡
│ Laptop   ┆ 4730        ┆ 1182.5    ┆ 4                │
│ Monitor  ┆ 1195        ┆ 298.75    ┆ 4                │
│ Keyboard ┆ 318         ┆ 79.5      ┆ 4                │
│ Mouse    ┆ 115         ┆ 28.75     ┆ 4                │
└──────────┴─────────────┴───────────┴──────────────────┘
```

## Why This Stack?

| Traditional Stack | 2026 Stack | Improvement |
|-------------------|------------|-------------|
| pip | uv | 10-100x faster |
| black + flake8 + isort + ... | Ruff | 7 tools → 1 tool |
| mypy | ty | 5-10x faster |
| pandas | Polars | 5-10x faster |
| Manual checks | pre-commit | Fully automated |

## Contributing

We use pre-commit hooks to maintain code quality. They run automatically on commit, but you can also run them manually:

```bash
pre-commit run --all-files
```

---

*Built with ❤️ using Python 3.14 and the 2026 toolkit*
