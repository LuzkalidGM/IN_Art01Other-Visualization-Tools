import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

app = dash.Dash(__name__)
data = pd.DataFrame({
    'Category': ['A', 'B', 'C'],
    'Value': [10, 20, 30]
})
fig = px.bar(data, x='Category', y='Value', title='Dash Dashboard Demo')

app.layout = html.Div([
    html.H1('Dash Dashboard Demo'),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    app.run_server(debug=True)
