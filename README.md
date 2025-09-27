# CORD-19 Metadata Analysis Project

## Overview

This project provides a complete workflow for exploring, cleaning, analyzing, and visualizing the CORD-19 metadata dataset using Python. It includes scripts for data loading, cleaning, analysis, and an interactive Streamlit app, as well as a Jupyter notebook for step-by-step data exploration.

## Project Structure

```
.
├── Data/
│   └── metadata.csv                # Raw metadata file
├── src/
│   ├── analysis.py                 # Data analysis and visualization
│   ├── data_clean.py               # Data cleaning script
│   ├── data_load.py                # Data loading and exploration
│   ├── enviroment.txt              # Environment dependencies
│   ├── exploration.ipynb           # Interactive data exploration notebook
│   └── streamlit_app.py            # Streamlit web app for interactive exploration
└── README.md                       # Project documentation
```

## Setup Instructions

1. **Clone the repository**
2. **Install dependencies**
   - Recommended: Create a virtual environment
   - Install required packages:
     ```sh
     pip install -r src/enviroment.txt
     ```
   - Or install manually:
     ```sh
     pip install pandas matplotlib seaborn wordcloud streamlit numpy
     ```
3. **Place the raw data**
   - Download `metadata.csv` and place it in the `Data/` directory.

## Usage

### 1. Data Loading and Exploration

Run the data loading script to get a quick overview of the raw data:

```sh
python src/data_load.py --data_path Data/metadata.csv
```

### 2. Data Cleaning

Clean the raw metadata and save the cleaned file:

```sh
python src/data_clean.py --data_path Data/metadata.csv --out_path Data/metadata_clean.csv
```

### 3. Data Analysis and Visualization

Generate summary plots and statistics:

```sh
python src/analysis.py --data_path Data/metadata_clean.csv --out_dir outputs/
```

- Outputs include:
  - Publications per year plot
  - Top journals bar chart
  - Word cloud of titles
  - Most common title words

### 4. Interactive Streamlit App

Launch the web app for interactive exploration:

```sh
streamlit run src/streamlit_app.py
```

- Use the sidebar to filter by year, journal, and number of rows.

### 5. Jupyter Notebook Exploration

Open `src/exploration.ipynb` for a step-by-step, interactive data exploration using pandas and matplotlib. The notebook demonstrates:

- Loading the first 100 rows of the dataset
- Data overview and summary statistics
- Visualizing missing values
- Publications over time
- Top journals
- Most common words in titles
- Saving a sample for quick checks

## Notes

- All scripts assume the data files are in the correct relative paths as shown above.
- The notebook and scripts are designed to be modular and reusable for similar metadata analysis projects.
- For large datasets, adjust the number of rows loaded as needed for performance.

## Requirements

- Python 3.7+
- pandas
- matplotlib
- seaborn
- wordcloud
- streamlit
- numpy

## License

This project is provided for educational and research purposes.

## Authors

- [Mnyamezeli Voyi]
- [Power learn Project]

---

For questions or contributions, please open an issue or submit a pull request.
# Python-Assignment-8
# Python-Assignment-8
# Python-Assignment-wk8
