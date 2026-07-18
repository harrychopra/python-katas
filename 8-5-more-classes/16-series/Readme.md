# Series

## Part 1 - A class named Series

Please write a class named `Series` with the following functionality:

```py
dexter = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
print(dexter)
```

Sample output

```txt
Dexter (8 seasons)
genres: Crime, Drama, Mystery, Thriller
no ratings

```

The constructor should take the title, the number of seasons and a list of genres for the series as its arguments.

## Part 2 - Adding reviews

Please implement the method `rate(rating: int)` which lets you add a rating between 0 and 5 to any series object. You will also need to adjust the `__str__` method so that in case there are ratings, the method prints out the number of ratings added, and their average rounded to one decimal point.

```py
dexter = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
dexter.rate(4)
dexter.rate(5)
dexter.rate(5)
dexter.rate(3)
dexter.rate(0)
print(dexter)
```

Sample output

```txt
Dexter (8 seasons)
genres: Crime, Drama, Mystery, Thriller
5 ratings, average 3.4 points

```

## Part 3 - Searching for series

Please implement these two functions which allow you to search through a list of series: `minimum_grade(rating: float, series_list: list)` and `includes_genre(genre: str, series_list: list)`.

Here is an example of how the new methods are used:

```py
s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
s1.rate(5)

s2 = Series("South Park", 24, ["Animation", "Comedy"])
s2.rate(3)

s3 = Series("Friends", 10, ["Romance", "Comedy"])
s3.rate(2)

series_list = [s1, s2, s3]

print("a minimum grade of 4.5:")
for series in minimum_grade(4.5, series_list):
    print(series.title)

print("genre Comedy:")
for series in includes_genre("Comedy", series_list):
    print(series.title)
```

Sample output

```txt
a minimum rating of 4.5:
Dexter
genre Comedy:
South Park
Friends

```
