tea_prices_inr={
    "Ginger Tea":85,
    "Lemon Tea":45,
    "Amla Tea":75
}

tea_price_usd={ tea:price for tea,price in tea_prices_inr.items()}
print(tea_price_usd)

number={x for x in range(1,100)}
print(number)