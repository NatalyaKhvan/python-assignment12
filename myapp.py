from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import plotly.data as pldata

df = pldata.gapminder()

countries = df["country"].drop_duplicates()

app = Dash(__name__)
server = app.server

app.layout = html.Div(
    [
        html.H1("GDP per Capita Growth Dashboard"),
        dcc.Dropdown(
            id="country-dropdown",
            options=[{"label": country, "value": country} for country in countries],
            value="Canada",
        ),
        dcc.Graph(id="gdp-growth"),
    ]
)


# Callback for updating graph based on selected country
@app.callback(Output("gdp-growth", "figure"), Input("country-dropdown", "value"))
def update_graph(selected_country):
    # Filter dataset for selected country
    country_df = df[df["country"] == selected_country]

    # Create line plot
    fig = px.line(
        country_df,
        x="year",
        y="gdpPercap",
        title=f"GDP per Capita Growth for {selected_country}",
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)
