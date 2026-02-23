import numpy as np
import pandas as pd

def load_color_lookup_table():
    data = {
        "color_name": ["Red", "Green", "Blue", "Yellow", "Black", "White", "Gray"],
        "R": [255, 0, 0, 255, 0, 255, 128],
        "G": [0, 255, 0, 255, 0, 255, 128],
        "B": [0, 0, 255, 0, 0, 255, 128]
    }
    return pd.DataFrame(data)

def recognize_color(rgb, color_df):
    r, g, b = rgb
    distances = np.sqrt(
        (color_df["R"] - r) ** 2 +
        (color_df["G"] - g) ** 2 +
        (color_df["B"] - b) ** 2
    )
    idx = distances.idxmin()
    return color_df.loc[idx, "color_name"], distances[idx]
