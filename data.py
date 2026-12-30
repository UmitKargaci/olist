from pathlib import Path
import pandas as pd


class Olist:
    """
    The Olist class provides methods to interact with Olist's e-commerce data.

    Methods:
        get_data():
            Loads and returns a dictionary where keys are dataset names (e.g., 'sellers', 'orders')
            and values are pandas DataFrames loaded from corresponding CSV files.

        ping():
            Prints "pong" to confirm the method is callable.
    """
    def get_data(self):
        """
        Olist csv dosyalarını {ad: DataFrame} sözlüğü olarak döndürür
        """
        csv_path = Path("~/.workintech/olist/data/csv").expanduser()
        file_paths = list(csv_path.iterdir())
        file_names = [path.name for path in file_paths if path.suffix == ".csv"]
        key_names = [
            name.replace("_dataset.csv", "").replace(".csv", "").replace("olist_", "")
            for name in file_names
        ]

        data = {}
        for key, name in zip(key_names, file_names):
            data[key] = pd.read_csv(csv_path / name)
        return data

    def ping(self):
        """
        You call ping I print pong.
        """
        print("pong")
