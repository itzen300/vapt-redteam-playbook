from security_headers import disclosed_headers, missing_headers


def test_all_present():
    headers = {
        "content-security-policy": "default-src 'self'; frame-ancestors 'none'",
        "Strict-Transport-Security": "max-age=31536000",
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "no-referrer",
        "Permissions-Policy": "geolocation=()",
    }
    assert missing_headers(headers) == []


def test_missing_and_case_insensitive():
    result = missing_headers({"x-frame-options": "DENY", "X-CONTENT-TYPE-OPTIONS": "nosniff"})
    assert "Content-Security-Policy" in result
    assert "Strict-Transport-Security" in result
    assert "X-Content-Type-Options" not in result
    assert "X-Frame-Options or CSP frame-ancestors" not in result


def test_hsts_not_expected_on_http():
    assert "Strict-Transport-Security" not in missing_headers({}, scheme="http")


def test_frame_protection_via_csp_only():
    result = missing_headers({"Content-Security-Policy": "frame-ancestors 'self'"})
    assert "X-Frame-Options or CSP frame-ancestors" not in result


def test_disclosure():
    assert disclosed_headers({"Server": "nginx/1.18", "x-powered-by": "Express"}) == [
        "Server: nginx/1.18", "X-Powered-By: Express"]
    assert disclosed_headers({}) == []
