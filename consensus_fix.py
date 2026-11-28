import unittest

def solve_consensus(api_client, data):
    """
    Giải quyết vấn đề consensus khi không có API client hoặc lỗi kết nối.
    """
    if api_client is None:
        return {"status": "error", "message": "No API client provided"}
    
    try:
        # Giả lập logic kiểm tra consensus
        result = api_client.get_consensus(data)
        return {"status": "success", "result": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}

class TestConsensus(unittest.TestCase):
    def test_no_client(self):
        self.assertEqual(solve_consensus(None, {})["status"], "error")

if __name__ == '__main__':
    unittest.main()
