import plotly.express as px

def sales_trend(df):

    trend = (
        df.groupby(
            df['Order Date'].dt.to_period('M')
        )['Sales']
        .sum()
        .reset_index()
    )

    trend['Order Date'] = trend['Order Date'].astype(str)

    fig = px.line(
        trend,
        x='Order Date',
        y='Sales',
        title='Monthly Sales Trend'
    )

    return fig


def profit_trend(df):

    trend = (
        df.groupby(
            df['Order Date'].dt.to_period('M')
        )['Profit']
        .sum()
        .reset_index()
    )

    trend['Order Date'] = trend['Order Date'].astype(str)

    fig = px.line(
        trend,
        x='Order Date',
        y='Profit',
        title='Monthly Profit Trend'
    )

    return fig


def top_products(df):

    products = (
        df.groupby('Product Name')['Sales']
        .sum()
        .reset_index()
        .sort_values(by='Sales', ascending=False)
        .head(10)
    )

    fig = px.bar(
        products,
        x='Product Name',
        y='Sales',
        title='Top 10 Products'
    )

    return fig


def sales_by_region(df):

    region = (
        df.groupby('Region')['Sales']
        .sum()
        .reset_index()
    )

    fig = px.pie(
        region,
        values='Sales',
        names='Region',
        title='Sales by Region'
    )

    return fig


def category_sales(df):

    category = (
        df.groupby('Category')['Sales']
        .sum()
        .reset_index()
    )

    fig = px.bar(
        category,
        x='Category',
        y='Sales',
        title='Sales by Category'
    )

    return fig