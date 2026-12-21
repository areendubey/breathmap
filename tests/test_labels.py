import pytest
from breathmap.labels import map_icbhi_labels

@pytest.mark.parametrize("c,w,expected", [(0,0,"normal_like"),(1,0,"crackle"),(0,1,"wheeze"),(1,1,"combined")])
def test_icbhi_mapping(c,w,expected):
    assert map_icbhi_labels(c,w) == expected

def test_reject_non_binary_label():
    with pytest.raises(ValueError): map_icbhi_labels(2,0)
