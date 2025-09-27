"""Produce visualizations: publications over time, top journals, word frequencies."""
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud
import os

sns.set(style='whitegrid')

def plot_publications_over_time(df, out_path):
	# Count by year
	years = df['pub_year'].dropna().astype(int).value_counts().sort_index()
	plt.figure(figsize=(10,5))
	plt.plot(years.index, years.values)
	plt.xlabel('Year')
	plt.ylabel('Number of papers')
	plt.title('Publications per year')
	plt.tight_layout()
	plt.savefig(os.path.join(out_path, 'publications_per_year.png'))
	plt.close()

def top_journals_bar(df, out_path, top_n=20):
	if 'journal' not in df.columns:
		return
	top = df['journal'].value_counts().head(top_n)
	plt.figure(figsize=(10,6))
	sns.barplot(x=top.values, y=top.index)
	plt.xlabel('Number of papers')
	plt.title(f'Top {top_n} journals by paper count')
	plt.tight_layout()
	plt.savefig(os.path.join(out_path, 'top_journals.png'))
	plt.close()

def wordcloud_titles(df, out_path):
	text = ' '.join(df['title'].dropna().astype(str).tolist())
	wc = WordCloud(width=1600, height=800, background_color='white', max_words=200)
	wc.generate(text)
	wc.to_file(os.path.join(out_path, 'title_wordcloud.png'))

def most_common_title_words(df, n=30):
	text = ' '.join(df['title'].dropna().astype(str).tolist()).lower()
	tokens = [t for t in text.split() if len(t) > 2]
	stopwords = set(['the','and','for','with','using','from','study','studies','covid','covid-19','sars-cov-2'])
	tokens = [t.strip('.,:;()[]"\'') for t in tokens if t not in stopwords]
	return Counter(tokens).most_common(n)

def main(data_path, out_dir):
	os.makedirs(out_dir, exist_ok=True)
	df = pd.read_csv(data_path, low_memory=False)

	# Basic checks
	if 'pub_year' not in df.columns:
		df['pub_year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year

	plot_publications_over_time(df, out_dir)
	top_journals_bar(df, out_dir)
	wordcloud_titles(df, out_dir)

	print('Top title words:', most_common_title_words(df, 30))
	print('Saved figures to', out_dir)

if __name__ == '__main__':
	parser = argparse.ArgumentParser()
	parser.add_argument('--data_path', default='Data/metadata_clean.csv', help='Path to the cleaned metadata CSV file (default: Data/metadata_clean.csv)')
	parser.add_argument('--out_dir', default='outputs/', help='Directory to save output figures (default: outputs/)')
	args = parser.parse_args()
	main(args.data_path, args.out_dir)