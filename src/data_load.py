"""Load metadata.csv and perform basic exploration."""
import argparse
import pandas as pd



# Load only the first 100 rows from the data
data_path = '../Data/metadata.csv'
df = pd.read_csv(data_path, nrows=100)
df.head()
def main(data_path):
	df = pd.read_csv(data_path, low_memory=False)

	print("Loaded metadata.csv")
	print("Shape:", df.shape)
	print("Columns:", df.columns.tolist())
	print("\nData types:\n", df.dtypes)

	print("\nFirst 5 rows:\n", df.head().to_string())

	# missing values summary for selected important columns
	important_cols = [c for c in ['title','abstract','publish_time','authors','journal'] if c in df.columns]
	print('\nMissing values (important cols):')
	print(df[important_cols].isna().sum())

	# basic numerical summary if any numeric columns exist
	print('\nNumeric summary:\n', df.describe(include='number'))

	# save a small sample for quick checks
	df.sample(200, random_state=0).to_csv('outputs/sample_200.csv', index=False)


if __name__ == '__main__':
	parser = argparse.ArgumentParser()
	parser.add_argument('--data_path', default='Data/metadata.csv', help='Path to the metadata CSV file (default: Data/metadata.csv)')
	args = parser.parse_args()
	main(args.data_path)






    