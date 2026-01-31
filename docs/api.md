# API Reference

## Functions

### `load_data(filename: str) -> pl.DataFrame`

Load sales data from a CSV file.

**Parameters:**
- `filename` (str): Path to the CSV file

**Returns:**
- `pl.DataFrame`: Polars DataFrame containing the sales data

**Example:**
```python
data = load_data("sales_data.csv")
print(len(data))  # Number of rows
```

---

### `calculate_total_sales(df: pl.DataFrame, product: str) -> int`

Calculate total sales for a specific product.

**Parameters:**
- `df` (pl.DataFrame): Sales data DataFrame
- `product` (str): Product name to calculate sales for

**Returns:**
- `int`: Total sales amount for the product

**Example:**
```python
total = calculate_total_sales(data, "Laptop")
print(f"Total Laptop sales: ${total}")
```

---

### `get_top_region(df: pl.DataFrame) -> str`

Find the region with the highest total sales.

**Parameters:**
- `df` (pl.DataFrame): Sales data DataFrame

**Returns:**
- `str`: Name of the top performing region

**Example:**
```python
top = get_top_region(data)
print(f"Top region: {top}")
```

---

### `get_sales_summary(df: pl.DataFrame) -> pl.DataFrame`

Get a summary of sales statistics by product.

**Parameters:**
- `df` (pl.DataFrame): Sales data DataFrame

**Returns:**
- `pl.DataFrame`: Summary with columns:
    - `product`: Product name
    - `total_sales`: Total sales amount
    - `avg_sales`: Average sales per transaction
    - `num_transactions`: Number of transactions

**Example:**
```python
summary = get_sales_summary(data)
print(summary)
```

## Data Schema

### Input CSV Format

```csv
date,product,sales,region
2024-01-15,Laptop,1200,North
2024-01-16,Mouse,25,South
...
```

**Columns:**
- `date` (str): Transaction date in YYYY-MM-DD format
- `product` (str): Product name
- `sales` (int): Sales amount in dollars
- `region` (str): Geographic region (North, South, East, West)
