def calculate_kpis(df):

    total_sales = df['Sales'].sum()

    total_profit = df['Profit'].sum()

    total_orders = len(df)

    total_quantity = df['Quantity'].sum()

    avg_order_value = total_sales / total_orders

    top_product = (
        df.groupby('Product Name')['Sales']
        .sum()
        .idxmax()
    )

    top_region = (
        df.groupby('Region')['Sales']
        .sum()
        .idxmax()
    )

    return {
        "Sales": total_sales,
        "Profit": total_profit,
        "Orders": total_orders,
        "Quantity": total_quantity,
        "AOV": avg_order_value,
        "Top Product": top_product,
        "Top Region": top_region
    }