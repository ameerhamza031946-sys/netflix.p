import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('netflix_titles.csv', encoding='latin1')
    # Clean data
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month_name()
    return df

df = load_data()

# Title
st.title('Netflix Dashboard')
st.markdown('Explore Netflix titles with interactive visualizations.')

# Sidebar filters
st.sidebar.header('Filters')
type_filter = st.sidebar.multiselect('Select Type', options=df['type'].unique(), default=df['type'].unique())
country_filter = st.sidebar.multiselect('Select Country', options=df['country'].dropna().unique(), default=[])
year_filter = st.sidebar.slider('Release Year', int(df['release_year'].min()), int(df['release_year'].max()), (int(df['release_year'].min()), int(df['release_year'].max())))

# Filter data
filtered_df = df[
    (df['type'].isin(type_filter)) &
    (df['release_year'].between(year_filter[0], year_filter[1]))
]
if country_filter:
    filtered_df = filtered_df[filtered_df['country'].isin(country_filter)]

# Overview metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric('Total Titles', len(filtered_df))
with col2:
    st.metric('Movies', len(filtered_df[filtered_df['type'] == 'Movie']))
with col3:
    st.metric('TV Shows', len(filtered_df[filtered_df['type'] == 'TV Show']))

# Type distribution
st.subheader('Type Distribution')
type_counts = filtered_df['type'].value_counts()
fig_type = px.pie(values=type_counts.values, names=type_counts.index, title='Movies vs TV Shows')
st.plotly_chart(fig_type)

# Release year distribution
st.subheader('Release Year Distribution')
year_counts = filtered_df['release_year'].value_counts().sort_index()
fig_year = px.bar(x=year_counts.index, y=year_counts.values, title='Titles by Release Year')
st.plotly_chart(fig_year)

# Top countries
st.subheader('Top Countries')
country_counts = filtered_df['country'].value_counts().head(10)
fig_country = px.bar(x=country_counts.index, y=country_counts.values, title='Top 10 Countries')
st.plotly_chart(fig_country)

# Ratings distribution
st.subheader('Ratings Distribution')
rating_counts = filtered_df['rating'].value_counts()
fig_rating = px.bar(x=rating_counts.index, y=rating_counts.values, title='Titles by Rating')
st.plotly_chart(fig_rating)

# Genres analysis
st.subheader('Genres Analysis')
genres = filtered_df['listed_in'].str.split(', ').explode().value_counts().head(10)
fig_genre = px.bar(x=genres.index, y=genres.values, title='Top 10 Genres')
st.plotly_chart(fig_genre)

# Data table
st.subheader('Data Table')
st.dataframe(filtered_df[['title', 'type', 'country', 'release_year', 'rating', 'listed_in']].head(100))
