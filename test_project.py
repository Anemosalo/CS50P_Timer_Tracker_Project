from project import sort,data_cruncher,calc_m
import pytest
def test_calc_m():
    assert calc_m("1h") ==60
    assert calc_m("50m")==50
    assert calc_m("1h 50m")==110
    assert calc_m("1H")==60
    assert calc_m("50M")==50
    assert calc_m("1H 50M")==110
    with pytest.raises(ValueError):
        calc_m("1Hour")
        calc_m("Hello")
        calc_m("50 minutes")
def test_sort():
    data = {"math":110 , "cs50": 125, "study":60}
    sorted_data = sort(data)
    assert sorted_data[0][0]== "study"
    assert sorted_data[-1][0]=="cs50"

def test_data_crhncher():
    data = [["2025-01-01","1:00","math","110"],[
        "2025-01-01","2:00","cs50","125"],
        ["2025-01-02","2:00","math","60"]
    ]

    dateSort ,catSort = data_cruncher(data)
    assert dateSort["2025-01-01"]== 235
    assert catSort["math"]==170
