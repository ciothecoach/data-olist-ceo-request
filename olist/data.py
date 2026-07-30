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
        Bu fonksiyon csv dosyalarını okur ve bir Python sözlüğü (dict) döndürür.
        """
        import os
        
        # 1. 'data/csv' klasörünün yolunu dinamik olarak buluyoruz
        csv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "csv")
        
        # 2. Klasördeki tüm .csv uzantılı dosyaların isimlerini listeliyoruz
        file_names = [f for f in os.listdir(csv_path) if f.endswith('.csv')]
        
        # 3. Dosya isimlerindeki gereksiz kısımları temizliyoruz (Örn: 'olist_orders_dataset.csv' -> 'orders')
        key_names = [
            name.replace('olist_', '').replace('_dataset', '').replace('.csv', '')
            for name in file_names
        ]
        
        # 4. Boş bir sözlük oluşturup, her bir csv dosyasını pandas tablosu olarak içine ekliyoruz
        data = {}
        for key, file_name in zip(key_names, file_names):
            data[key] = pd.read_csv(os.path.join(csv_path, file_name))
            
        # 5. En önemli kısım: Veriyi geri döndürüyoruz!
        return data

    def ping(self):
        """
        You call ping I print pong.
        """
        print("pong")
