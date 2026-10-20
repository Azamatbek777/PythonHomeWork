import pandas as pd
import sqlite3

conn = sqlite3.connect("chinook.db")
customers = pd.read_sql_query("SELECT * FROM customers", conn)
print(customers.head(10))
conn.close()
'''
iris = pd.read_json("iris.json")
print(iris.shape)
print(iris.columns)

titanic = pd.read_excel("titanic.xlsx")
print(titanic.head())

flights = pd.read_parquet("flights.parquet")
print(flights.info())

movies = pd.read_csv("movie.csv")
print(movies.sample(10))

iris.columns = iris.columns.str.lower()
iris_selected = iris[["sepal_length", "sepal_width"]]
print(iris_selected.head())

age_above_30 = titanic[titanic["Age"] > 30]
print(age_above_30)

print(titanic["Sex"].value_counts())

flights_selected = flights[["origin", "dest", "carrier"]]
print(flights_selected)

print(flights["dest"].nunique())

long_movies = movies[movies["duration"] > 120]
sorted_movies = long_movies.sort_values(by="director_facebook_likes", ascending=False)
print(sorted_movies)

print(iris.mean(numeric_only=True))
print(iris.median(numeric_only=True))
print(iris.std(numeric_only=True))

print(titanic["Age"].min())
print(titanic["Age"].max())
print(titanic["Age"].sum())

director_likes = movies.groupby("director_name")["director_facebook_likes"].sum()
print(director_likes.idxmax())

longest_movies = movies.sort_values(by="duration", ascending=False).head(5)
print(longest_movies[["movie_title", "director_name", "duration"]])

print(flights.isnull().sum())

num_cols = flights.select_dtypes(include="number").columns
for col in num_cols:
    flights[col] = flights[col].fillna(flights[col].mean())

print(flights.isnull().sum())

'''
