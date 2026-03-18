from fastmcp import Client


class MCPTools:
    def __init__(self):
        self.client = Client("http://localhost:8000")

    def compute_rms(self, signal):
        return self.client.call("compute_rms", {"signal": signal})

    def detect_peak(self, signal):
        return self.client.call("detect_peak", {"signal": signal})
