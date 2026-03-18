from fastmcp import FastMCP
import numpy as np

mcp = FastMCP("SignalTools")


@mcp.tool()
def compute_rms(signal: list[float]) -> float:
    """Compute RMS value of a signal."""
    arr = np.array(signal)
    return float(np.sqrt(np.mean(arr**2)))


@mcp.tool()
def detect_peak(signal: list[float]) -> float:
    """Return max peak value."""
    return float(max(signal))


if __name__ == "__main__":
    mcp.run(transport="http", port=8000)