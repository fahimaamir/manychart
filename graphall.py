import plotly.express as px
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import numpy as np
import altair as alt


st.html("""
    <style>
        .stMainBlockContainer {
            max-width:350rem;
            max-hight:10rem;
        }
    </style>
    """
)


df5 = pd.DataFrame( 3 * np.random.rand(4, 3), index=['a', 'b', 'c', 'd'], columns=['x','y','z'])
#df5 = pd.DataFrame( 3 * np.random.rand(4, 1), index=['a', 'b', 'c', 'd'], columns=['x'])
st.write(df5)





#st.pyplot(df5.plot.pie(subplots=True, figsize=(8, 4)).figure)





df5.plot.pie(subplots=True, figsize=(8, 4))
st.pyplot(plt.gcf())
st.bar_chart(df5)
st.area_chart(df5)
st.line_chart(df5)



# Create a sample DataFrame
data = {'Category': ['A', 'B', 'C', 'D'],
        'Value': [10, 20, 15, 25]}
df = pd.DataFrame(data)

# Create a pie chart using Plotly Express
fig = px.pie(df, values='Value', names='Category', title='Distribution of Categories')

# Display the chart in Streamlit
st.plotly_chart(fig)


# Create a pie chart using Matplotlib
fig, ax = plt.subplots()
ax.pie(df['Value'], labels=df['Category'], autopct='%1.1f%%', startangle=90)
ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.title('Distribution of Categories')

# Display the chart in Streamlit
st.pyplot(fig)



# Create a pie chart using Altair
chart = alt.Chart(df).mark_arc().encode(
    theta=alt.Theta(field="Value", type="quantitative"),
    color=alt.Color(field="Category", type="nominal")
)

# Display the chart in Streamlit
st.altair_chart(chart)


df_new_index = df.set_index('Category')
df_new_index.plot.pie(subplots=True, figsize=(8, 4))
st.pyplot(plt.gcf())



#https://waynestalk.com/en/python-pie-donut-sunburst-charts-en/
sizes = [100, 500, 70, 54, 440]
labels = ['Apple', 'Banana', 'Mango', 'Grapes', 'Orange']
colors = ['#FF0000', '#0000FF', '#FFFF00', '#ADFF2F', '#FFA500']
explode = (0.05, 0.05, 0.05, 0.05, 0.05)

plt.pie(sizes, colors=colors, labels=labels,
        autopct='%1.1f%%', pctdistance=0.85, 
        explode=explode)

centre_circle = plt.Circle((0, 0), 0.70, fc='white')
fig = plt.gcf()

fig.gca().add_artist(centre_circle)
plt.title('Favourite Fruit Survey')

plt.legend(labels, loc="upper right")
#st.pyplot(plt.gcf()) # instead of plt.show()
st.pyplot(fig) # instead of plt.show()



data = dict(
    number=[39, 27.4, 20.6, 11, 2],
    stage=["Website visit", "Downloads", "Potential customers", "Requested price", "invoice sent"])
fig1 = px.funnel(data, x='number', y='stage')
#fig.show()
st.plotly_chart(fig1)



dfg = pd.DataFrame(dict(
        Business='MUHAMMAD;FAHIM;AAMIR;Beauty & Spas;Burgers-Restaurants;Pizza;Mexican Restaurants;Modern European-Restaurants;Chineese'.split(';'),
        aniticipation=[0] * 9,
        enjoyment=[6., 1., 6., 33.,150., 19.5, 9, 43, 81],
        sad=[1., 2., 1., 3., 13.5, 3, 4, 2, 11],
        disgust=[1, 1, 0, 3, 37, 3, 89, 32, 41],
        anger=[1.5, 2.1, 4.2, 9.4, 19.3, 3.5, 3.8, 3, 1.7],
        surprise=[3, 0, 0, 2, 12, 1, 29, 32, 11],
        fear=[0, 1, 1, 9, 22, 1, 19, 52, 21],
        trust=[0] * 9
    ))

st.write(dfg)
fig, axes = plt.subplots(3, 3, figsize=(10, 6))
#fig, axes = plt.subplots(2, 3, figsize=(10, 6))

for i, (idx, row) in enumerate(dfg.set_index('Business').iterrows()):
    ax = axes[i // 3, i % 3]
    row = row[row.gt(row.sum() * .01)]
    ax.pie(row, labels=row.index, autopct='%1.1f%%',startangle=30)
    ax.set_title(idx)
    #plt.legend()
    

fig.subplots_adjust(wspace=.2)

st.pyplot(plt)
