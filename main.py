from agent_graph import build_graph

if __name__ == "__main__":
    graph = build_graph()

    query = "compute rms of this signal"

    result = graph.invoke({
        "query": query,
        "signal": None,
        "result": None
    })

    print(result["result"])
