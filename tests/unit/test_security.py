import pytest

from jwt import InvalidTokenError
from app.core.security import hash_password, verify_password, create_access_token, decode_access_token, create_refresh_token, decode_refresh_token

def test_password_hash():
    test_password = "random_password_123"
    hashed_password = hash_password(test_password)

    # verify password
    assert True == verify_password(test_password, hashed_password=hashed_password)

def test_password_incorrect():
    test_password = "random_password_123"
    hashed_password = hash_password(test_password)

    # verify password
    assert False == verify_password("wrong_passwor", hashed_password=hashed_password)

def test_access_token_creation_and_decoding():
    test_sub_user_id = "318e7ba6-c2ac-48b5-86ff-8bad94df631c"
    token = create_access_token(test_sub_user_id)
    decoded_token = decode_access_token(token=token)
    assert test_sub_user_id == decoded_token["sub"]

def tamper_token(valid_token: str) -> str:
    header, payload, signature = valid_token.split(".")

    tampered_signature = (
        ("A" if signature[0] != "A" else "B") + signature[1:]
    )

    return f"{header}.{payload}.{tampered_signature}"

def test_access_token_creation_and_decoding_with_invalid_signature():
    test_sub_user_id = "318e7ba6-c2ac-48b5-86ff-8bad94df631c"
    token = create_access_token(test_sub_user_id)

    # tamper token 
    tampered_token = tamper_token(token)

    with pytest.raises(InvalidTokenError, match="Invalid token"):
        decode_access_token(tampered_token)
