import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def load_data(path="data/metadata.csv"):
    """Load dataset and add a 'year' column."""
    df = pd.read_csv(path, low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors="coerce")
    df['year'] = df['publish_time'].dt.year
    return df

def plot_wordcloud(text_series, title="Word Cloud"):
    """Generate a word cloud from a pandas Series."""
    text = " ".join(str(t) for t in text_series.dropna())
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title(title)
    plt.show()
