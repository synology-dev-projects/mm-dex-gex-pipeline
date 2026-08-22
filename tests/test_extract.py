from extract import extract_data, authenticate_and_get_session

def test_extract():
    extract_data()
    print("Done")

def test_get_cookie():
    login_url = "https://tools.tradingedge.club/dex/chart"
    cookie=authenticate_and_get_session(login_url=login_url, password="GoWithTheFlow")
    print(cookie)