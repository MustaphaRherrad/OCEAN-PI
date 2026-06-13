import psutil
print(f"RAM disponible : {psutil.virtual_memory().available / 1e9:.1f} GB")