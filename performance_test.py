import time

from wealthtool_v2 import (
    ClientManager,
    InvestmentAVLTree,
    RecommendationHeap,
    PortfolioGraph,
)


# Dataset sizes for testing
sizes = [100, 1000, 5000, 10000]


print("\nPERFORMANCE TEST RESULTS")
print("-" * 90)

print(
    f"{'Size':<10}"
    f"{'Client Search':<18}"
    f"{'AVL Search':<18}"
    f"{'Heap Retrieve':<18}"
    f"{'Portfolio View':<18}"
)

print("-" * 90)


for size in sizes:

    # =====================================================
    # CLIENT MANAGER TEST
    # =====================================================

    client_manager = ClientManager()

    for i in range(size):

        client_manager.add_client(
            f"C{i}",
            f"Client{i}",
            "Moderate"
        )

    start = time.perf_counter()

    for i in range(size):

        client_manager.find_client(
            f"C{i}"
        )

    end = time.perf_counter()

    client_search_time = end - start


    # =====================================================
    # AVL TREE TEST
    # =====================================================

    investment_tree = InvestmentAVLTree()

    for i in range(size):

        investment_tree.add_investment(
            i,
            f"Stock{i}"
        )

    start = time.perf_counter()

    investment_tree.search(
        investment_tree.root,
        size // 2
    )

    end = time.perf_counter()

    avl_search_time = end - start


    # =====================================================
    # HEAP TEST
    # =====================================================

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


    # =====================================================
    # GRAPH TEST
    # =====================================================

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


    # =====================================================
    # OUTPUT RESULTS
    # =====================================================

    print(
        f"{size:<10}"
        f"{client_search_time:<18.6f}"
        f"{avl_search_time:<18.6f}"
        f"{heap_time:<18.6f}"
        f"{graph_time:<18.6f}"
    )


print("-" * 90)

print("\nPerformance testing complete.")

# =====================================================
# MEMORY MANAGEMENT TEST
# =====================================================

from wealthtool_v2 import TransactionHistory


print("\nTRANSACTION MEMORY TEST")
print("-" * 40)


history = TransactionHistory(
    max_transactions=1000
)


# Add more transactions than the limit
for i in range(2000):

    history.add_transaction(
        f"Stock{i}",
        "BUY"
    )


print(
    "Transactions Added:",
    2000
)


print(
    "Transactions Stored:",
    len(history.view_transactions())
)


print(
    "Memory Limit:",
    history.max_transactions
)
