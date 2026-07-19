from dataclasses import dataclass, field
from typing import override


@dataclass
class Series:
    title: str
    seasons: int
    genres: list[str]
    ratings: list[int] = field(default_factory=list[int])

    def rate(self, rating: int) -> None:
        if not 0 <= rating <= 5:
            raise ValueError("Rating must be an integer value between 0 and 5")
        self.ratings.append(rating)

    def average_rating(self) -> float:
        return sum(self.ratings) / len(self.ratings) if len(self.ratings) > 0 else 0

    @override
    def __str__(self) -> str:
        rating_str = (
            f"{len(self.ratings)} ratings, average {self.average_rating():.1f} points"
            if len(self.ratings) > 0
            else "no ratings"
        )
        return (
            f"{self.title} ({self.seasons} "
            + f"{'seasons' if self.seasons > 1 else 'season'})\n"
            + f"genres: {', '.join(self.genres)}\n"
            + rating_str
        )


def minimum_grade(rating: float, series_list: list[Series]) -> list[Series]:
    return [s for s in series_list if s.average_rating() >= rating]


def includes_genre(genre: str, series_list: list[Series]) -> list[Series]:
    return [s for s in series_list if genre in s.genres]


if __name__ == "__main__":
    dexter = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    dexter.rate(4)
    dexter.rate(5)
    dexter.rate(5)
    dexter.rate(3)
    dexter.rate(0)
    print(dexter)
    print("---------------")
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
