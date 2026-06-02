from extract import *
from transform import *
from load import *

spotify = extract_spotify()

grammy = extract_grammy()

spotify = clean_spotify(spotify)

grammy = clean_grammy(grammy)

merged = merge_data(
    spotify,
    grammy
)

save_csv(merged)
load_to_postgres(merged)
print("ETL completado")