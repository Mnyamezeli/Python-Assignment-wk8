"""Perform cleaning: handle missing values, convert dates, add features."""
import argparse
import pandas as pd
import numpy as np




def add_abstract_wordcount(df, col='abstract'):
	df['abstract_word_count'] = df[col].fillna('').map(lambda s: len(str(s).split()))
	return df




def prepare_dates(df, date_col='publish_time'):
	# sometimes publish_time has just year or year-month
	df[date_col] = pd.to_datetime(df[date_col], errors='coerce', infer_datetime_format=True)
	df['pub_year'] = df[date_col].dt.year
	return df




def basic_clean(df):
	# Drop rows with no title
	if 'title' in df.columns:
		df = df[df['title'].notna()].copy()

	# Fill NaN abstracts with empty strings
	if 'abstract' in df.columns:
		df['abstract'] = df['abstract'].fillna('')

	# Create simple journal name cleanup
	if 'journal' in df.columns:
		df['journal'] = df['journal'].fillna('Unknown').astype(str).str.strip()

	# Authors cleanup
	if 'authors' in df.columns:
		df['authors'] = df['authors'].fillna('')

	return df




def main(data_path, out_path):
	df = pd.read_csv(data_path, low_memory=False)

	print('Original shape:', df.shape)
	df = basic_clean(df)
	df = prepare_dates(df, 'publish_time' if 'publish_time' in df.columns else 'publish_time')
	df = add_abstract_wordcount(df, 'abstract' if 'abstract' in df.columns else 'abstract')

	print('Cleaned shape:', df.shape)
	df.to_csv(out_path, index=False)
	print('Saved cleaned dataset to', out_path)


if __name__ == '__main__':
	parser = argparse.ArgumentParser()
	parser.add_argument('--data_path', default='Data/metadata.csv', help='Path to the metadata CSV file (default: Data/metadata.csv)')
	parser.add_argument('--out_path', default='Data/metadata_clean.csv', help='Path to save the cleaned CSV file (default: Data/metadata_clean.csv)')
	args = parser.parse_args()
	main(args.data_path, args.out_path)