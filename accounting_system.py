class Manager:
    """Simple accounting manager that registers actions and executes them."""

    def __init__(self, initial_balance=0):
        self.balance = initial_balance
        self.history = []
        self.operations = {}

    def assign(self, name):
        """Register a function as an operation under the provided name."""

        def decorator(func):
            self.operations[name] = func

            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)

            return wrapper

        return decorator

    def execute(self, name, *args, **kwargs):
        """Execute a registered operation by name."""
        if name not in self.operations:
            raise KeyError(f"Unknown operation: {name}")
        return self.operations[name](self, *args, **kwargs)
