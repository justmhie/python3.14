import polars as pl


def load_data(filename: str) -> pl.DataFrame:
    return pl.read_csv(filename)


def calculate_total_sales(df: pl.DataFrame, product: str) -> int:
    result = df.filter(pl.col("product") == product).select(pl.col("sales").sum())
    return result.item() if len(result) > 0 else 0


def get_top_region(df: pl.DataFrame) -> str:
    region_sales = (
        df.group_by("region").agg(pl.col("sales").sum()).sort("sales", descending=True)
    )
    return region_sales.row(0)[0]


def get_sales_summary(df: pl.DataFrame) -> pl.DataFrame:
    return (
        df.group_by("product")
        .agg(
            [
                pl.col("sales").sum().alias("total_sales"),
                pl.col("sales").mean().alias("avg_sales"),
                pl.col("sales").count().alias("num_transactions"),
            ]
        )
        .sort("total_sales", descending=True)
    )


def main() -> None:
    # Load data
    print("📊 Loading sales data...")
    data = load_data("sales_data.csv")
    print(f"✅ Loaded {len(data)} rows\n")

    # Calculate laptop sales
    laptop_sales = calculate_total_sales(data, "Laptop")
    print(f"💻 Total Laptop sales: ${laptop_sales:,}")

    # Find top region
    top_region = get_top_region(data)
    print(f"🏆 Top performing region: {top_region}\n")

    # Show summary
    print("📈 Sales Summary by Product:")
    print(get_sales_summary(data))
    # This will cause a type error!


# wrong = calculate_total_sales(data, 12345)  # Should be string, not int!


if __name__ == "__main__":
    main()
