import math

type Stations = dict[str, tuple[float, float]]


def get_station_data(filename: str) -> Stations:
    stations: Stations = {}
    with open(filename) as f:
        next(f)
        for line in f:
            long, lat, _, name, *_ = line.strip().split(";")
            stations[name] = (float(long), float(lat))
    return stations


def distance(stations: Stations, station1: str, station2: str) -> float:
    long1, lat1 = stations[station1]
    long2, lat2 = stations[station2]
    x_km = (long1 - long2) * 55.26
    y_km = (lat1 - lat2) * 111.2
    return math.sqrt(x_km**2 + y_km**2)


def greatest_distance(stations: Stations) -> tuple[str, str, float]:
    longest = 0
    from_station = ""
    to_station = ""
    station_names = list(stations)
    for i in range(len(station_names)):
        name1 = station_names[i]
        for name2 in station_names[i + 1 :]:
            dist = distance(stations, name1, name2)
            if dist > longest:
                longest = dist
                from_station, to_station = name1, name2
    return (from_station, to_station, longest)


if __name__ == "__main__":
    stations = get_station_data("stations1.csv")
    d = distance(stations, "Designmuseo", "Hietalahdentori")
    print(d)
    d = distance(stations, "Viiskulma", "Kaivopuisto")
    print(d)
    station1, station2, greatest = greatest_distance(stations)
    print(station1, station2, greatest)
