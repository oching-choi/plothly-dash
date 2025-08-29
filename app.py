import dash
from dash import dcc, html

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Hello Dash!"),
    dcc.Graph(
        figure={
            'data': [{'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar'}],
            'layout': {'title': '간단한 막대 그래프'}
        }
    )
])

if __name__ == "__main__":
    app.run(debug=True)

# 실행: python app.py
# http://127.0.0.1:8050/