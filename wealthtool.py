"""
Wealth Management Portfolio Analysis and Recommendation System
Proof of Concept - Deliverable 2

This implementation demonstrates the core data structures
proposed in Deliverable 1:

1. Hash Table (Client Records)
2. Binary Search Tree (Investment Organization)
3. Heap (Investment Recommendations)
4. Graph (Portfolio Relationships)
5. List (Transaction History)
"""

import heapq


# =====================================================
# HASH TABLE (CLIENT MANAGEMENT)
# =====================================================

class ClientManager:
    """
    Manage client records using a Python dictionary.
    """

    def __init__(self):
        self.clients = {}

    def add_client(self, client_id, name, risk_profile):
        """
        Add a new client record.
        """

        self.clients[client_id] = {
            "name": name,
            "risk_profile": risk_profile
        }

        print(f"Client {client_id} added successfully.")

    def find_client(self, client_id):
        """
        Search for a client by ID.
        """

        return self.clients.get(client_id, "Client not found.")

    def delete_client(self, client_id):
        """
        Remove a client record.
        """

        if client_id in self.clients:
            del self.clients[client_id]
            print(f"Client {client_id} deleted successfully.")
        else:
            print("Client not found.")


# =====================================================
# BINARY SEARCH TREE (INVESTMENT ORGANIZATION)
# =====================================================

class TreeNode:
    """
    Node used in the investment tree.
    """

    def __init__(self, risk_score, symbol):
        self.risk_score = risk_score
        self.symbol = symbol
        self.left = None
        self.right = None


class InvestmentBST:
    """
    Binary Search Tree that organizes investments
    according to risk score.
    """

    def __init__(self):
        self.root = None

    def insert(self, node, risk_score, symbol):
        """
        Insert a new investment into the BST.
        """

        if node is None:
            return TreeNode(risk_score, symbol)

        if risk_score < node.risk_score:
            node.left = self.insert(
                node.left,
                risk_score,
                symbol
            )

        else:
            node.right = self.insert(
                node.right,
                risk_score,
                symbol
            )

        return node

    def add_investment(self, risk_score, symbol):
        """
        Insert a new investment into the tree.
        """

        self.root = self.insert(
            self.root,
            risk_score,
            symbol
        )

    def search(self, node, risk_score):
        """
        Search the BST for a risk score.
        """

        if node is None:
            return None

        if node.risk_score == risk_score:
            return node

        if risk_score < node.risk_score:
            return self.search(node.left, risk_score)

        return self.search(node.right, risk_score)

    def inorder_traversal(self, node):
        """
        Display investments in ascending order
        of risk score.
        """

        if node:

            self.inorder_traversal(node.left)

            print(
                f"Risk Score: {node.risk_score}, "
                f"Symbol: {node.symbol}"
            )

            self.inorder_traversal(node.right)


# =====================================================
# HEAP (INVESTMENT RECOMMENDATIONS)
# =====================================================

class RecommendationHeap:
    """
    Priority queue for investment recommendations.
    """

    def __init__(self):
        self.recommendations = []

    def add_recommendation(self, score, symbol):
        """
        Add a recommendation.

        Negative values are used because
        heapq is a min-heap by default.
        """

        heapq.heappush(
            self.recommendations,
            (-score, symbol)
        )

    def get_best_recommendation(self):
        """
        Retrieve the highest-ranked recommendation.
        """

        if not self.recommendations:
            return "No recommendations available."

        score, symbol = heapq.heappop(
            self.recommendations
        )

        return symbol, -score


# =====================================================
# GRAPH (PORTFOLIO RELATIONSHIPS)
# =====================================================

class PortfolioGraph:
    """
    Graph represented with an adjacency list.
    """

    def __init__(self):
        self.graph = {}

    def add_portfolio(self, portfolio_name):
        """
        Create a new portfolio.
        """

        if portfolio_name not in self.graph:
            self.graph[portfolio_name] = []

    def add_investment(self, portfolio_name, symbol):
        """
        Add an investment to a portfolio.
        """

        if portfolio_name in self.graph:
            self.graph[portfolio_name].append(symbol)

    def view_portfolio(self, portfolio_name):
        """
        Display securities in a portfolio.
        """

        return self.graph.get(
            portfolio_name,
            "Portfolio not found."
        )


# =====================================================
# LIST (TRANSACTION HISTORY)
# =====================================================

class TransactionHistory:
    """
    Store transactions in chronological order
    using a Python list.
    """

    def __init__(self):
        self.transactions = []

    def add_transaction(self, symbol, action):
        """
        Add a new transaction to the history.
        """

        transaction = {
            "symbol": symbol,
            "action": action
        }

        self.transactions.append(transaction)

    def view_transactions(self):
        """
        Display all transactions.
        """

        return self.transactions


# =====================================================
# TEST CASES / DEMONSTRATION
# =====================================================

if __name__ == "__main__":

    print("\nCLIENT MANAGEMENT TEST")
    print("-" * 40)

    client_manager = ClientManager()

    client_manager.add_client(
        "C001",
        "John Smith",
        "Moderate"
    )

    print(client_manager.find_client("C001"))

    client_manager.delete_client("C001")

    print(client_manager.find_client("C001"))

    print("\nINVESTMENT BST TEST")
    print("-" * 40)

    bst = InvestmentBST()

    bst.add_investment(5, "VTI")
    bst.add_investment(3, "AAPL")
    bst.add_investment(7, "MSFT")

    print("Inorder Traversal:")
    bst.inorder_traversal(bst.root)

    result = bst.search(bst.root, 5)

    if result:
        print(
            f"\nFound Investment: "
            f"{result.symbol}"
        )
    else:
        print("\nInvestment not found.")

    print("\nRECOMMENDATION HEAP TEST")
    print("-" * 40)

    recommendation_heap = RecommendationHeap()

    recommendation_heap.add_recommendation(
        9.5,
        "AAPL"
    )

    recommendation_heap.add_recommendation(
        8.7,
        "MSFT"
    )

    print(
        "Best Recommendation:",
        recommendation_heap.get_best_recommendation()
    )

    print("\nPORTFOLIO GRAPH TEST")
    print("-" * 40)

    portfolio_graph = PortfolioGraph()

    portfolio_graph.add_portfolio(
        "Portfolio_A"
    )

    portfolio_graph.add_investment(
        "Portfolio_A",
        "AAPL"
    )

    portfolio_graph.add_investment(
        "Portfolio_A",
        "MSFT"
    )

    print(
        portfolio_graph.view_portfolio(
            "Portfolio_A"
        )
    )

    print("\nTRANSACTION HISTORY TEST")
    print("-" * 40)

    history = TransactionHistory()

    history.add_transaction(
        "AAPL",
        "BUY"
    )

    history.add_transaction(
        "MSFT",
        "SELL"
    )

    print("Transaction History:")

    for transaction in history.view_transactions():
        print(transaction)
        
        print("\nEDGE CASE TESTS")
    print("-" * 40)

    # Test searching for a client that does not exist
    print("\nSearching for a nonexistent client:")
    print(client_manager.find_client("C999"))

    # Test deleting a client that does not exist
    print("\nDeleting a nonexistent client:")
    client_manager.delete_client("C999")

    # Test searching for an investment that does not exist
    print("\nSearching for a nonexistent investment:")
    missing_investment = bst.search(bst.root, 10)

    if missing_investment:
        print(missing_investment.symbol)
    else:
        print("Investment not found.")

    # Test retrieving a recommendation from an empty heap
    print("\nRetrieving from an empty recommendation heap:")
    empty_heap = RecommendationHeap()

    print(
        empty_heap.get_best_recommendation()
    )

    # Test viewing a portfolio that does not exist
    print("\nViewing a nonexistent portfolio:")
    print(
        portfolio_graph.view_portfolio(
            "Portfolio_X"
        )
    )

    # Test viewing transaction history when empty
    print("\nViewing an empty transaction history:")

    empty_history = TransactionHistory()

    print(
        empty_history.view_transactions()
    )
