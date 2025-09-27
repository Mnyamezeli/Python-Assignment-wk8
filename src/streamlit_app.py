import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import seaborn as sns



@st.cache_data
def load_data(data_path):
	return pd.read_csv(data_path, low_memory=False)


st.title('CORD-19 Metadata Explorer')
st.write('Simple Streamlit app to explore CORD-19 `metadata.csv`.')


DATA_PATH = 'data/metadata_clean.csv'


st.sidebar.header('Controls')
num_rows = st.sidebar.slider('Rows to display', 5, 200, 20)
year_filter = st.sidebar.slider('Publication year (min,max)', 2015, 2025, (2019, 2021))
journal = st.sidebar.text_input('Filter by journal (contains)')


try:
	df = load_data(DATA_PATH)
except Exception as e:
	st.error(f'Could not load {DATA_PATH}. Make sure you ran data_clean.py and placed the file.')
	st.stop()


 # Filter
if 'pub_year' in df.columns:
	df = df[(df['pub_year'] >= year_filter[0]) & (df['pub_year'] <= year_filter[1])]
if journal:
	df = df[df['journal'].str.contains(journal, case=False, na=False)]


st.subheader('Data sample')
st.dataframe(df.head(num_rows))


st.subheader('Publications per year')
if 'pub_year' in df.columns:
	counts = df['pub_year'].value_counts().sort_index()
	fig, ax = plt.subplots()
	ax.plot(counts.index, counts.values)
	st.pyplot(fig)


st.subheader('Top journals')
if 'journal' in df.columns:
	top = df['journal'].value_counts().head(10)
	fig, ax = plt.subplots()
	sns.barplot(x=top.values, y=top.index, ax=ax)
	st.pyplot(fig)


st.subheader('Title Word Cloud')
text = ' '.join(df['title'].dropna().astype(str).tolist())
wc = WordCloud(width=800, height=400, background_color='white').generate(text)
fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wc, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)


st.write('You can download the cleaned CSV from the `data/` folder in this repo.')