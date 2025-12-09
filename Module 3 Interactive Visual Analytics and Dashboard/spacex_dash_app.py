# spacex_dash_app.py

import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# ----------------------------------------------------
# 1) Read data
# ----------------------------------------------------
spacex_df = pd.read_csv("spacex_launch_dash.csv")

# Min / max payload (used as default slider range)
min_payload = spacex_df['Payload Mass (kg)'].min()
max_payload = spacex_df['Payload Mass (kg)'].max()

# ----------------------------------------------------
# 2) Build Dash app
# ----------------------------------------------------
app = Dash(__name__)

# Dropdown options (All Sites + each individual site)
launch_site_options = [{'label': 'All Sites', 'value': 'All Sites'}]
for site in spacex_df['Launch Site'].unique():
    launch_site_options.append({'label': site, 'value': site})

app.layout = html.Div(children=[
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center',
                   'color': '#503D36',
                   'fontSize': 40}),

    # ----- Launch Site dropdown -----
    dcc.Dropdown(
        id='site-dropdown',
        options=launch_site_options,
        value='All Sites',                      # default
        placeholder="Select a Launch Site here",
        searchable=True
    ),
    html.Br(),

    # ----- Pie chart -----
    html.Div(dcc.Graph(id='success-pie-chart')),
    html.Br(),

    html.P("Payload range (Kg):"),

    # ----- Payload RangeSlider -----
    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        value=[min_payload, max_payload],
        marks={
            0: '0',
            2500: '2500 (Kg)',
            5000: '5000 (Kg)',
            7500: '7500 (Kg)',
            10000: '10000 (Kg)'
        },
    ),
    html.Br(),

    # ----- Scatter chart -----
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])

# ----------------------------------------------------
# 3) Pie chart callback
# ----------------------------------------------------
@app.callback(
    Output('success-pie-chart', 'figure'),
    Input('site-dropdown', 'value')
)
def update_pie(selected_site):
    """Pie:
       - All Sites  -> total successful launches per site
       - One site   -> success vs failure for that site
    """
    if selected_site == 'All Sites':
        df_grouped = (
            spacex_df
            .groupby('Launch Site', as_index=False)['class']
            .sum()
        )
        fig = px.pie(
            df_grouped,
            values='class',
            names='Launch Site',
            title='Total Successful Launches by Site'
        )
    else:
        df_site = spacex_df[spacex_df['Launch Site'] == selected_site]
        counts = df_site['class'].value_counts().sort_index()

        # 0 -> Failure, 1 -> Success
        fig = px.pie(
            names=['Failure', 'Success'],
            values=[counts.get(0, 0), counts.get(1, 0)],
            title=f'Success vs Failure for site {selected_site}'
        )

    return fig

# ----------------------------------------------------
# 4) Scatter chart callback
# ----------------------------------------------------
@app.callback(
    Output('success-payload-scatter-chart', 'figure'),
    [Input('site-dropdown', 'value'),
     Input('payload-slider', 'value')]
)
def update_scatter(selected_site, payload_range):
    """Scatter:
       - Filters by payload range and (optionally) site,
         shows correlation between payload and success.
    """
    low, high = payload_range

    # Filter by payload range
    mask_payload = (
        (spacex_df['Payload Mass (kg)'] >= low) &
        (spacex_df['Payload Mass (kg)'] <= high)
    )
    df_filtered = spacex_df[mask_payload]

    # Filter by site if not 'All Sites'
    if selected_site != 'All Sites':
        df_filtered = df_filtered[df_filtered['Launch Site'] == selected_site]

    # Debug line (see row count in terminal if needed)
    # print("Rows in scatter df:", len(df_filtered))

    fig = px.scatter(
        df_filtered,
        x='Payload Mass (kg)',
        y='class',
        color='Booster Version Category',
        title=('Correlation between Payload and Launch Outcome - '
               f"{selected_site if selected_site != 'All Sites' else 'All Sites'}"),
        labels={
            'Payload Mass (kg)': 'Payload Mass (kg)',
            'class': 'Launch Outcome'
        }
    )

    # Show 0/1 as Failure/Success on y-axis
    fig.update_yaxes(
        tickmode='array',
        tickvals=[0, 1],
        ticktext=['Failure', 'Success']
    )

    return fig

# ----------------------------------------------------
# 5) Run
# ----------------------------------------------------
if __name__ == '__main__':
    app.run_server()
