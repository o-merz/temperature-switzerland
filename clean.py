"""
Prepare MeteoSwiss NBCN homogeneous data series for analysis.
"""
import pandas as pd

BASE = "https://data.geo.admin.ch/ch.meteoschweiz.ogd-nbcn"
META_STATIONS = f"{BASE}/ogd-nbcn_meta_stations.csv"

def load_all(stations: list[str], period: {'m', 'y'}) -> pd.DataFrame:
    """
    Load monthly or yearly data for several stations, stack them
    into one long table and parse dates.
    """
    data = []
    for station in stations:
        station = station.lower()
        url = f'{BASE}/{station}/ogd-nbcn_{station}_{period}.csv'
        data.append(pd.read_csv(url, sep=';', encoding='cp1252'))
    df = pd.concat(data)
    df.reference_timestamp = pd.to_datetime(df.reference_timestamp, format='%d.%m.%Y %H:%M')
    return df
    
def load_stations_meta(path: str = META_STATIONS) -> pd.DataFrame:
    """Station list with name and altitude indexed by abbreviation."""
    stations = pd.read_csv(path, sep=';', encoding='cp1252')
    stations.columns = stations.columns.str.removeprefix('station_')
    stations['height_kmasl'] = stations['height_masl'] / 1000
    stations = stations[['abbr', 'name', 'height_kmasl']]
    stations = stations.set_index('abbr')
    return stations

def incomplete_stations(df: pd.DataFrame, start_date: str, end_date: str,
                        freq: str, variable: str) -> list[str]:
    """
    Stations that do not have all the data for a time series of `variable` from `start_date` to
    `end_date` with time frequency `freq`.
    """
    full_count = len(pd.date_range(start_date, end_date, freq=freq))
    row_counts = (df.query('@end_date >= reference_timestamp >= @start_date')
                  .groupby('station_abbr')[variable]
                  .count()
                  .reindex(df.station_abbr.unique(), fill_value=0)
                  )
    incomplete = row_counts[row_counts < full_count].index
    return incomplete.tolist()

def avg_yearly_means(df: pd.DataFrame, start_year: int, end_year: int) -> pd.DataFrame:
    """
    Time series with the average homogeneous yearly means of the stations.
    """
    start = f'{start_year}-01-01'
    end = f'{end_year}-12-31'
    s = (df.query('@end >= reference_timestamp >= @start')
         .groupby('reference_timestamp')
         .ths200y0
         .mean()
         )
    s = s.set_axis(s.index.year)
    s = s.rename_axis('year')
    return s.reset_index()

def yearly_means(df: pd.DataFrame, start_year: int, end_year: int) -> pd.DataFrame:
    """
    Time series with the homogeneous yearly means of every station in wide
    format and indexed by year.
    """
    start = f'{start_year}-01-01'
    end = f'{end_year}-12-31'
    wide =(df.query('@end >= reference_timestamp >= @start')
           .pivot(columns='station_abbr', index='reference_timestamp', values='ths200y0')
    )
    wide = wide.set_index(wide.index.year)
    wide = wide.rename_axis('year')
    return wide

def seasonal_means(df: pd.DataFrame, start_year: int, end_year: int) -> pd.DataFrame:
    """
    Time series with the seasonal averages of the homogeneous monthly means in
    wide format and indexed by year.
    """
    start = f'{start_year}-03-01'
    end = f'{end_year+1}-02-01'
    long = df.query('@end >= reference_timestamp >= @start')
    long = long.resample('QS-DEC', on='reference_timestamp').ths200m0.mean().reset_index()
    conversion = {3: 'spring', 6: 'summer', 9: 'fall', 12: 'winter'}
    long = long.assign(season=long.reference_timestamp.dt.month.map(conversion),
                       year=long.reference_timestamp.dt.year)
    wide = long.pivot(columns='season', index='year', values='ths200m0')
    return wide
    

    
