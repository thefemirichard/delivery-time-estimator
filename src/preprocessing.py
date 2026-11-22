"""Data cleaning and preparation. Owner: Data Preprocessing member.

Rule: the app must prepare a new delivery in exactly the same way as the
training data, so keep every step in here (ideally inside one sklearn Pipeline).
"""
import pandas as pd

TARGET = "time_taken"
# Nigerian project data. While it is being collected, build and test on
# "dataset/kaggle_reference.csv" (India, reference only) by changing this path.
DATA_PATH = "dataset/data.csv"


def load_raw_data(path: str = DATA_PATH) -> pd.DataFrame:
    """Read the raw CSV."""
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw data.

    TODO (see section 2 of the Model Guide). The steps below are for the Kaggle
    reference file; adapt them to the Nigerian fields in dataset/source.md:
    - strip extra spaces; turn the text "NaN" into real missing values
    - convert age, ratings, multiple_deliveries to numbers
    - strip "(min) " from Time_taken(min) and convert to int
    - strip "conditions " from Weatherconditions
    - remove impossible rows (e.g. rating of 6) and fix bad coordinates
    - create distance (from the 4 coordinate columns), day of week,
      time of day and pickup wait
    - rename columns to short lower-case names (target must be `time_taken`)
    """
    raise NotImplementedError("Preprocessing member: implement clean_data")


def build_preprocessor():
    """Return an sklearn ColumnTransformer/Pipeline that encodes categories,
    scales numbers and handles missing values.

    TODO: one-hot encode unordered categories, ordinal-encode traffic
    (low < medium < high < jam), decide how to treat missing values.
    """
    raise NotImplementedError("Preprocessing member: implement build_preprocessor")
