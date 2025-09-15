from bokeh.plotting import figure, output_file, show
from bokeh.io import curdoc
from bokeh.models import ColumnDataSource

output_file('bokeh_dashboard.html')
data = {'Category': ['A', 'B', 'C'], 'Value': [10, 20, 30]}
source = ColumnDataSource(data=data)
p = figure(x_range=data['Category'], title='Bokeh Dashboard Demo', toolbar_location=None)
p.vbar(x='Category', top='Value', width=0.9, source=source)
p.xgrid.grid_line_color = None
p.y_range.start = 0
show(p)
