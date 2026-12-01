def led_resistor(vcc, vled, current):
    return (vcc - vled) / current

supply = 3.3
led_drop = 2.0
r = led_resistor(supply, led_drop, 0.010)
print("LED resistor:", round(r), "ohm")
print("Supply:", supply, "V")
