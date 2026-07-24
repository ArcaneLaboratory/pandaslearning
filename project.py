# import numpy as np
# import matplotlib.pyplot as plt
import pandas as pd

divs = []

for i in range(0, 101):
    divs.append(i/10)

text_data = pd.read_csv("imdb_top_movies_1980_2026.csv")

# text_data["average_rating"].plot(kind="hist", bins=divs)
# text_data.sort_values("average_rating").display(100)
# plt.show()

text_data = text_data.sort_values(by=["year"])
years = text_data["year"].unique()

big_movie_cutoff = 50000 # the number of votes needed to count a movie as well known

sliced_data = []
movie_strings = []
total_votes = 0

for year in years:
    sliced_data.append(text_data.loc[text_data['year'] == year])

for item in sliced_data:    
    item = item[item["num_votes"] > big_movie_cutoff].sort_values("average_rating", ascending=False)
    movie_strings.append(f"The highest rated movie of {item.values[0][3]} is {item.values[0][1]}")
    total_votes += item.agg({"num_votes": ["sum"]})
    # item["average_rating"].plot(kind="hist", bins=divs)
    # print(item)
    # print(item.mean(numeric_only=True))

# plt.show()
# print(text_data.mean(numeric_only=True))


for item in movie_strings:
    print(item)

total_votes = total_votes["num_votes"].values[0] # normalize

print(f"The total number of votes cast for popular movies is {total_votes}")