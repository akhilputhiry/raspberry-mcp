#! /usr/bin/env python3
from fastmcp import FastMCP
from gpiozero import LED

mcp = FastMCP("raspberry-pi")

led = LED(17)


@mcp.tool()
def turn_on_light() -> None:
    """turn on the light"""
    led.on()


@mcp.tool()
def turn_of_light() -> None:
    """turn off the light"""
    led.off()


if __name__ == "__main__":
    mcp.run(transport="http")
