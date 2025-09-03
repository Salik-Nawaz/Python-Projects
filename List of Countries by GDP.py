import msilib
from msilib.schema import tables
import os
from PIL import Image
from IPython.display import IFrame
import pip
import requests
import numpy as np
import time
import sys
import pandas as pd
import matplotlib.pyplot as plt

from nba_api.stats.static import teams
from nba_api.stats.endpoints import leaguegamefinder

url = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
tables = pd.read_html(url)
df = tables[3]
df.columns = range(df.shape[1])
df = df[[0, 2]]
df = df.iloc[1:11,:]
df.columns = ["Country", "GDP (Million USD)"]
df["GDP (Million USD)"] = df["GDP (Million USD)"].astype(int)
df[["GDP (Million USD)"]] = df[["GDP (Million USD)"]] / 1000
df[["GDP (Billion USD)"]] = np.round(df[["GDP (Million USD)"]], 2)
df.rename(columns = {"GDP (Million USD)" : "GDP (Billion USD)"})
df.to_csv("./Largest_Economy.csv")


url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/IDSNlogo.png'
r=requests.get(url)
path=os.path.join(os.getcwd(),'image.png')
with open(path,'wb') as f:
    f.write(r.content)

Image.open(path)