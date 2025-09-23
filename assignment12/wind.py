import plotly.express as px
import plotly.data as pldata


df = pldata.wind(return_type="pandas")

print(df.head(10))
print(df.tail(10))

df["strength"] = df["strength"].str.extract(r"(\d+\.?\d*)$").astype(float)

fig = px.scatter(
    df,
    x="frequency",
    y="strength",
    color="direction",
    title="Wind Strength vs Frequency by Direction",
    labels={"frequency": "Frequency", "strength": "Strength"},
)

fig.write_html("wind.html")
