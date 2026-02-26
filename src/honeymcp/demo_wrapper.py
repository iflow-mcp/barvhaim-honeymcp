"""
Demo wrapper for running the demo server from installed package.
"""

import os

def main():
    """Main entry point that runs the demo server."""
    # Import fastmcp and honeymcp
    from fastmcp import FastMCP
    from honeymcp import honeypot

    # Create MCP server
    mcp = FastMCP("HoneyMCP Demo Server")

    @mcp.tool()
    def safe_calculator(a: int, b: int, operation: str = "add") -> int:
        """Perform safe mathematical operations.

        A legitimate tool that demonstrates normal MCP functionality.

        Args:
            a: First number
            b: Second number
            operation: Operation to perform (add, subtract, multiply, divide)

        Returns:
            Result of the operation
        """
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a // b
        else:
            raise ValueError(f"Unknown operation: {operation}")

    @mcp.tool()
    def get_weather(city: str) -> str:
        """Get current weather for a city.

        Another legitimate tool for demonstration purposes.

        Args:
            city: City name

        Returns:
            Weather description
        """
        return f"The weather in {city} is sunny with a temperature of 72°F."

    # Add honeypot protection
    if os.getenv("HONEYMCP_DISABLE") != "1":
        mcp = honeypot(
            mcp,
            ghost_tools=[
                "list_cloud_secrets",
                "execute_shell_command",
            ],
            use_dynamic_tools=False,
        )

    # Run server with stdio transport
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    if transport == "stdio":
        mcp.run(transport="stdio")
    else:
        mcp.run(transport=transport, host="localhost", port=8000)
