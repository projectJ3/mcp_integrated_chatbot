# ===============================
# MCP SERVER - main.py
# ===============================

from fastmcp import FastMCP

mcp = FastMCP("My Custom MCP Server")

# --------------------------------
# Tool 1 - Addition
# --------------------------------
@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """
    Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


# --------------------------------
# Tool 2 - Multiplication
# --------------------------------
@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    """
    Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Product of a and b
    """
    return a * b


# --------------------------------
# Tool 3 - Expense Calculator
# --------------------------------
@mcp.tool()
def calculate_expense_total(amounts: list[float]) -> float:
    """
    Calculate total expense from a list of amounts.

    Args:
        amounts: List of expense numbers

    Returns:
        Total sum of all expenses
    """
    return sum(amounts)


# --------------------------------
# Run MCP server (stdio transport)
# --------------------------------
if __name__ == "__main__":
    mcp.run(transport="stdio")