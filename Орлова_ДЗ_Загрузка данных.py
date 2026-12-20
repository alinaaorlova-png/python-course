import json
from plotly.graph_objs import Layout
from plotly import offline

filename = 'eq_data_30_day_m1.json'
with open(filename) as f:
    all_eq_data = json.load(f)

all_eq_dicts = all_eq_data['features']
mags, lons, lats, hover_texts = [], [], [], []

#задание 16.6:
for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [5 * mag for mag in mags],  # размер маркера зависит от магнитуды
        'color': mags,                      # цвет тоже зависит от магнитуды
        'colorscale': 'Viridis',
        'reversescale': True,               # тёмный цвет - самые сильные землетрясения
        'colorbar': {'title': 'Magnitude'},
    },
}]

#задание 16.7
map_title = all_eq_data['metadata']['title']
my_layout = Layout(title=map_title) #автоматический заголовок
fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='global_earthquakes.html')