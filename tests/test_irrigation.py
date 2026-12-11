import pytest
from irrigation_engine import recommend_irrigation
def test_low_moisture(): assert recommend_irrigation("tomato",2,24,"clear")["decision"]=="Irrigation may be needed"
def test_rain_defers(): assert recommend_irrigation("tomato",2,24,"rain")["decision"]=="Defer and reassess"
def test_sufficient_moisture(): assert recommend_irrigation("tomato",2,45,"clear")["decision"]=="No immediate irrigation suggested"
@pytest.mark.parametrize("m",[-1,101])
def test_invalid_moisture(m):
    with pytest.raises(ValueError): recommend_irrigation("tomato",2,m,"clear")
def test_zero_area():
    with pytest.raises(ValueError): recommend_irrigation("tomato",0,25,"clear")
def test_unknown_crop():
    with pytest.raises(ValueError): recommend_irrigation("banana",2,25,"clear")
