import pandas as pd, pytest
from core.privacy_controls import check_frame, PrivacyError

@pytest.mark.parametrize("frame", [
    {"password": ["x"]}, {"note": ["a@b.com"]}, {"synthetic_sample": ["abc"]}])
def test_rejected(frame):
    with pytest.raises(PrivacyError):
        check_frame(pd.DataFrame(frame))

def test_value_not_leaked():
    with pytest.raises(PrivacyError) as err:
        check_frame(pd.DataFrame({"note": ["secret@b.com"]}))
    assert "secret" not in str(err.value)

def test_password_manager_column_allowed():
    check_frame(pd.DataFrame({"password_manager": ["yes", "no"]}))

@pytest.mark.parametrize("col", ["password", "user_password", "password_1"])
def test_password_columns_still_rejected(col):
    with pytest.raises(PrivacyError):
        check_frame(pd.DataFrame({col: ["x"]}))
