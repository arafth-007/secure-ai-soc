from app import detect_brute_force


def test_high_severity_brute_force():
    result = detect_brute_force("50 failed login attempts from IP 192.168.1.50")
    assert result["threat"] == "Possible Brute Force Attack"
    assert result["severity"] == "HIGH"


def test_medium_severity_suspicious_login():
    result = detect_brute_force("7 failed login attempts from IP 10.0.0.5")
    assert result["threat"] == "Suspicious Login Activity"
    assert result["severity"] == "MEDIUM"


def test_successful_login():
    result = detect_brute_force("User logged in successfully")
    assert result["threat"] == "Insufficient Evidence"
    assert result["severity"] == "UNKNOWN"


def test_no_matching_pattern():
    result = detect_brute_force("Unusual network activity detected")
    assert result["threat"] == "Insufficient Evidence"
    assert result["severity"] == "UNKNOWN"
def test_alternative_authentication_failure_format():
    result = detect_brute_force(
        "Authentication failures detected: 30 attempts from 10.0.0.8"
    )
    assert result["threat"] == "Possible Brute Force Attack"
    assert result["severity"] == "HIGH"
def test_authentication_failures_format():
    result = detect_brute_force(
        "30 authentication failures from IP 10.0.0.8"
    )
    assert result["threat"] == "Possible Brute Force Attack"
    assert result["severity"] == "HIGH"
