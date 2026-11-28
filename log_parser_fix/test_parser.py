from parser import parse_log_line

def test_parser():
    line = "2023-10-27 10:00:00 - INFO - System started"
    result = parse_log_line(line)
    assert result['level'] == 'INFO'
    assert result['message'] == 'System started'
    print("Test passed!")

if __name__ == "__main__":
    test_parser()
