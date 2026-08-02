import time
import random
import sys

sys.setrecursionlimit(20000)


from wealthtool import (
    ClientManager,
    InvestmentBST,
    RecommendationHeap,
    PortfolioGraph
)


sizes = [100, 1000, 5000]


print("\nPHASE 2 PERFORMANCE TEST")
print("-" * 90)


print(
    f"{'Size':<10}"
    f"{'Client Search':<18}"
    f"{'BST Search':<18}"
    f"{'Heap Retrieve':<18}"
    f"{'Portfolio View':<18}"
)


print("-" * 90)


for size in sizes:


    # ==========================================
    # CLIENT MANAGER TEST
    # ==========================================

    client_manager = ClientManager()


    for i in range(size):

        client_manager.clients[f"C{i}"] = {
            "name": f"Client{i}",
            "risk_profile": "Moderate"
        }


    start = time.perf_counter()


    for i in range(size):

        client_manager.find_client(
            f"C{i}"
        )


    end = time.perf_counter()

    client_time = end - start



    # ==========================================
    # BST TEST
    # ==========================================

    bst = InvestmentBST()


    values = list(range(size))
    random.shuffle(values)


    for value in values:

        bst.add_investment(
            value,
            f"Stock{value}"
        )


    target = values[size // 2]


    start = time.perf_counter()


    bst.search(
        bst.root,
        target
    )


    end = time.perf_counter()

    bst_time = end - start



    # ==========================================
    # HEAP TEST
    # ==========================================

    heap = RecommendationHeap()


    for i in range(size):

        heap.add_recommendation(
            i,
            f"Stock{i}"
        )


    start = time.perf_counter()


    heap.get_best_recommendation()


    end = time.perf_counter()

    heap_time = end - start



    # ==========================================
    # GRAPH TEST
    # ==========================================

    graph = PortfolioGraph()


    graph.add_portfolio(
        "Portfolio_A"
    )


    for i in range(size):

        graph.add_investment(
            "Portfolio_A",
            f"Stock{i}"
        )


    start = time.perf_counter()


    graph.view_portfolio(
        "Portfolio_A"
    )


    end = time.perf_counter()

    graph_time = end - start



    # ==========================================
    # OUTPUT RESULTS
    # ==========================================

    print(
        f"{size:<10}"
        f"{client_time:<18.6f}"
        f"{bst_time:<18.6f}"
        f"{heap_time:<18.6f}"
        f"{graph_time:<18.6f}"
    )


print("-" * 90)
print("Phase 2 testing complete.")
