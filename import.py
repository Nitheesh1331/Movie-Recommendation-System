import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load user ratings for movies
column_names = ['user_id', 'item_id', 'rating', 'timestamp']
df = pd.read_csv('file.tsv', sep='\t', names=column_names)
print(df.head())
