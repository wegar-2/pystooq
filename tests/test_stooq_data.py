from datetime import date

import pandas as pd

from pystooq.stooq_data import stooq_data


def test_stooq_data():
    data = stooq_data(
        tickers=["PKO", "TPE"],
        start=date(2020, 4, 1),
        end=date(2022, 12, 31)
    )
    assert isinstance(data, pd.DataFrame)
