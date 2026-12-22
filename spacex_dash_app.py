from pathlib import Path
import pandas as pd
from dash import Dash,html,dcc,Input,Output
import plotly.express as px
df=pd.read_csv(Path(__file__).with_name('spacex_launch_dash.csv'))
app=Dash(__name__)
app.layout=html.Div([html.H1('SpaceX Launch Records Dashboard'),dcc.Dropdown(id='site-dropdown',options=[{'label':'All sites','value':'ALL'}]+[{'label':s,'value':s} for s in sorted(df['Launch Site'].unique())],value='ALL'),dcc.Graph(id='success-pie-chart'),dcc.RangeSlider(id='payload-slider',min=0,max=10000,step=100,value=[0,10000]),dcc.Graph(id='success-payload-scatter-chart')])
@app.callback(Output('success-pie-chart','figure'),Input('site-dropdown','value'))
def pie(site):
    if site=='ALL': return px.pie(df[df['class']==1],names='Launch Site',title='Successful landings by site')
    return px.pie(df[df['Launch Site']==site],names='class',title=site+' landing outcomes')
@app.callback(Output('success-payload-scatter-chart','figure'),Input('site-dropdown','value'),Input('payload-slider','value'))
def scatter(site,span):
    d=df[df['Payload Mass (kg)'].between(*span)]
    if site!='ALL': d=d[d['Launch Site']==site]
    return px.scatter(d,x='Payload Mass (kg)',y='class',color='Booster Version Category')
if __name__=='__main__': app.run(debug=False)
