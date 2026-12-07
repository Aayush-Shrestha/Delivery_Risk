"""Download the dataset from kagglehub"""
from pathlib import Path
import shutil
import kagglehub

dest_dir = "data/raw"
target_path = Path(dest_dir)

cached_path = Path(kagglehub.dataset_download("olistbr/brazilian-ecommerce"))
for csv_file in cached_path.glob("*.csv"):
    shutil.copy2(csv_file, target_path / csv_file.name)