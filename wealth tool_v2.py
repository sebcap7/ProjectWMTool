import heapq


class ClientManager:
    """
    Manage client records using a Python dictionary.
    Includes caching for frequently accessed clients.
    """

    def __init__(self):
        self.clients = {}
        self.cache = {}

    def add_client(self, client_id, name, risk_profile):

        self.clients[client_id] = {
            "name": name,
            "risk_profile": risk_profile
        }

        print(f"Client {client_id} added successfully.")

    def find_client(self, client_id):

        # Check cache first
        if client_id in self.cache:
            return self.cache[client_id]

        result = self.clients.get(client_id)

        if result:
            self.cache[client_id] = result

        return result if result else "Client not found."

    def delete_client(self, client_id):

        if client_id in self.clients:

            del self.clients[client_id]

            if client_id in self.cache:
                del self.cache[client_id]

            print(f"Client {client_id} deleted successfully.")

        else:
            print("Client not found.")


class AVLNode:
    """
    Node used in the AVL Tree.
    """

    def __init__(self, risk_score, symbol):

        self.risk_score = risk_score
        self.symbol = symbol

        self.left = None
        self.right = None

        self.height = 1


class InvestmentAVLTree:
    """
    Self-balancing AVL Tree used for
    organizing investments by risk score.
    """

    def __init__(self):
        self.root = None

    def height(self, node):

        if node is None:
            return 0

        return node.height

    def get_balance(self, node):

        if node is None:
            return 0

        return (
            self.height(node.left)
            - self.height(node.right)
        )

    def right_rotate(self, y):

        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        y.height = (
            max(
                self.height(y.left),
                self.height(y.right)
            ) + 1
        )

        x.height = (
            max(
                self.height(x.left),
                self.height(x.right)
            ) + 1
        )

        return x

    def left_rotate(self, x):

        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        x.height = (
            max(
                self.height(x.left),
                self.height(x.right)
            ) + 1
        )

        y.height = (
            max(
                self.height(y.left),
                self.height(y.right)
            ) + 1
        )

        return y

    def insert(self, node, risk_score, symbol):

        if node is None:
            return AVLNode(
                risk_score,
                symbol
            )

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

        node.height = 1 + max(
            self.height(node.left),
            self.height(node.right)
        )

        balance = self.get_balance(node)

        # Left Left
        if (
            balance > 1
            and risk_score < node.left.risk_score
        ):
            return self.right_rotate(node)

        # Right Right
        if (
            balance < -1
            and risk_score > node.right.risk_score
        ):
            return self.left_rotate(node)

        # Left Right
        if (
            balance > 1
            and risk_score > node.left.risk_score
        ):

            node.left = self.left_rotate(
                node.left
            )

            return self.right_rotate(node)

        # Right Left
        if (
            balance < -1
            and risk_score < node.right.risk_score
        ):

            node.right = self.right_rotate(
                node.right
            )

            return self.left_rotate(node)

        return node

    def add_investment(
        self,
        risk_score,
        symbol
    ):

        self.root = self.insert(
            self.root,
            risk_score,
            symbol
        )

    def search(
        self,
        node,
        risk_score
    ):

        if (
            node is None or
            node.risk_score == risk_score
        ):
            return node

        if risk_score < node.risk_score:

            return self.search(
                node.left,
                risk_score
            )

        return self.search(
            node.right,
            risk_score
        )

    def inorder_traversal(self, node):

        if node:

            self.inorder_traversal(node.left)

            print(
                f"Risk Score: {node.risk_score}, "
                f"Symbol: {node.symbol}"
            )

            self.inorder_traversal(node.right)


class RecommendationHeap:
    """
    Priority queue for investment recommendations.
    """

    def __init__(self):
        self.recommendations = []

    def add_recommendation(
        self,
        score,
        symbol
    ):

        heapq.heappush(
            self.recommendations,
            (-score, symbol)
        )

    def get_best_recommendation(self):

        if not self.recommendations:
            return "No recommendations available."

        score, symbol = heapq.heappop(
            self.recommendations
        )

        return symbol, -score


class PortfolioGraph:
    """
    Graph represented using sets.

    Sets improve membership testing and
    automatically prevent duplicates.
    """

    def __init__(self):
        self.graph = {}

    def add_portfolio(
        self,
        portfolio_name
    ):

        if portfolio_name not in self.graph:
            self.graph[portfolio_name] = set()

    def add_investment(
        self,
        portfolio_name,
        symbol
    ):

        if portfolio_name in self.graph:
            self.graph[portfolio_name].add(symbol)

    def view_portfolio(
        self,
        portfolio_name
    ):

        if portfolio_name in self.graph:
            return list(
                self.graph[portfolio_name]
            )

        return "Portfolio not found."

class TransactionHistory:
    """
    Store transactions in chronological order.

    To improve memory efficiency, only the
    most recent transactions are retained.
    """

    def __init__(self, max_transactions=1000):
        self.transactions = []
        self.max_transactions = max_transactions


    def add_transaction(self, symbol, action):
        """
        Add a new transaction.
        """

        transaction = {
            "symbol": symbol,
            "action": action
        }

        self.transactions.append(transaction)

        # Limit memory usage by keeping only
        # the most recent transactions
        if len(self.transactions) > self.max_transactions:
            self.transactions.pop(0)


    def view_transactions(self):
        """
        Return all stored transactions.
        """

        return self.transactions


    def find_transactions_by_symbol(self, symbol):
        """
        Return all transactions for a symbol.
        """

        return [
            transaction
            for transaction in self.transactions
            if transaction["symbol"] == symbol
        ]
