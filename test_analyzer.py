import polars as pl
from analyzer import calculate_total_sales, get_sales_summary, get_top_region, load_data


def test_load_data():
    df = load_data("sales_data.csv")
    assert len(df) > 0
    assert "product" in df.columns
    assert "sales" in df.columns


def test_calculate_total_sales():
    # Create test data
    test_data = pl.DataFrame(
        {
            "product": ["Laptop", "Laptop", "Mouse", "Laptop"],
            "sales": [1000, 1500, 50, 500],
            "region": ["North", "South", "East", "West"],
        }
    )

    # Test Laptop sales
    result = calculate_total_sales(test_data, "Laptop")
    assert result == 3000  # 1000 + 1500 + 500

    # Test Mouse sales
    result = calculate_total_sales(test_data, "Mouse")
    assert result == 50


def test_calculate_sales_nonexistent_product():
    test_data = pl.DataFrame(
        {
            "product": ["Laptop", "Mouse"],
            "sales": [1000, 50],
            "region": ["North", "South"],
        }
    )

    result = calculate_total_sales(test_data, "Keyboard")
    assert result == 0  # No keyboards in data


def test_get_top_region():
    test_data = pl.DataFrame(
        {
            "product": ["Laptop", "Mouse", "Laptop", "Keyboard"],
            "sales": [2000, 50, 1000, 100],
            "region": ["North", "South", "North", "East"],
        }
    )

    result = get_top_region(test_data)
    assert result == "North"  # North has 3000 total (2000 + 1000)


def test_get_sales_summary():
    test_data = pl.DataFrame(
        {
            "product": ["Laptop", "Laptop", "Mouse"],
            "sales": [1000, 1200, 50],
            "region": ["North", "South", "East"],
        }
    )

    result = get_sales_summary(test_data)

    # Check structure
    assert "product" in result.columns
    assert "total_sales" in result.columns
    assert "avg_sales" in result.columns
    assert "num_transactions" in result.columns

    # Check Laptop stats
    laptop_row = result.filter(pl.col("product") == "Laptop").row(0, named=True)
    assert laptop_row["total_sales"] == 2200
    assert laptop_row["avg_sales"] == 1100
    assert laptop_row["num_transactions"] == 2
