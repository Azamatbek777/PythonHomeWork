import pandas as pd
import sqlite3

# 1. Inner Join
conn = sqlite3.connect("chinook.db")
customers = pd.read_sql_query("SELECT * FROM customers", conn)
invoices = pd.read_sql_query("SELECT * FROM invoices", conn)

inner_join = pd.merge(customers, invoices, on="CustomerId", how="inner")
invoice_count = inner_join.groupby("CustomerId")["InvoiceId"].count()
print(invoice_count)


# 2. Left va Outer Join
movie = pd.read_csv("movie.csv")

df1 = movie[["director_name", "color"]]
df2 = movie[["director_name", "num_critic_for_reviews"]]

left_join = pd.merge(df1, df2, on="director_name", how="left")
outer_join = pd.merge(df1, df2, on="director_name", how="outer")

print(len(left_join))
print(len(outer_join))


# 3. Titanic GroupBy
titanic = pd.read_csv("titanic.csv")

grouped = titanic.groupby("Pclass").agg({
    "Age": "mean",
    "Fare": "sum",
    "PassengerId": "count"
})

print(grouped)


# 4. Movie Multi Group
movie_group = movie.groupby(["color", "director_name"]).agg({
    "num_critic_for_reviews": "sum",
    "duration": "mean"
})

print(movie_group)


# 5. Flights Group
flights = pd.read_csv("flights.csv")

flight_group = flights.groupby(["Year", "Month"]).agg({
    "FlightNum": "count",
    "ArrDelay": "mean",
    "DepDelay": "max"
})

print(flight_group)


# 6. Age guruhini aniqlash
def age_group(age):
    if age < 18:
        return "Child"
    else:
        return "Adult"

titanic["Age_Group"] = titanic["Age"].apply(age_group)
print(titanic.head())


# 7. Salary normalization
employee = pd.read_csv("employee.csv")

employee["normalized_salary"] = employee.groupby("department")["salary"].transform(
    lambda x: (x - x.min()) / (x.max() - x.min())
)

print(employee.head())


# 8. Film davomiyligi bo'yicha tur
def movie_length(d):
    if d < 60:
        return "Short"
    elif d <= 120:
        return "Medium"
    else:
        return "Long"

movie["length_type"] = movie["duration"].apply(movie_length)
print(movie.head())


# 9. Titanic pipeline
def survived(df):
    return df[df["Survived"] == 1]

def fill_age(df):
    df["Age"] = df["Age"].fillna(df["Age"].mean())
    return df

def fare_age(df):
    df["Fare_Per_Age"] = df["Fare"] / df["Age"]
    return df

titanic_pipe = titanic.pipe(survived).pipe(fill_age).pipe(fare_age)
print(titanic_pipe.head())


# 10. Flights pipeline
def delay_filter(df):
    return df[df["DepDelay"] > 30]

def delay_hour(df):
    df["Delay_Per_Hour"] = df["DepDelay"] / df["AirTime"]
    return df

flight_pipe = flights.pipe(delay_filter).pipe(delay_hour)
print(flight_pipe.head())
