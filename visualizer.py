import pandas as pd
import matplotlib.pyplot as plt


def plot_tone_distribution(results):
    df = pd.DataFrame(results)
    counts = df["label"].value_counts()
    counts.plot(kind="bar")
