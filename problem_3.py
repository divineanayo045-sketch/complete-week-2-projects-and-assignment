def power_summary(**daily_hours):
    """
    Accepts keyword args where key=day name, value=hours of power 0-24.
    Prints summary table showing each day's power hours and outage hours.
    If value is not a number, print warning and skip that day.
    """
    summary = {}

    for day, hours in daily_hours.items():
        try:
            hours = float(hours)
            if 0 <= hours <= 24:
                outage = 24 - hours
                summary[day] = {"power": hours, "outage": outage}
            else:
                print(f"Warning: {hours} is not a valid hour for {day}, skipping.")
        except (TypeError, ValueError):
            print(f"Warning: {hours} is not a valid number for {day}, skipping.")

    # Print table
    print(f"{'Day':<10} | {'Power (hrs)':<11} | {'Outage (hrs)'}")
    for day, data in summary.items():
        print(f"{day:<10} | {data['power']:<11} | {data['outage']}")

    return summary

def fuel_cost(hours_without_power, litres_per_hour=0.8, price_per_litre=1200):
    """
    Calculates total generator fuel cost for outage hours.
    hours_without_power: list of daily outage hours.
    litres_per_hour: default 0.8. price_per_litre: default 1200.
    Raises ValueError if litres_per_hour or price_per_litre is 0 or negative.
    Returns total cost rounded to 2 decimal places.
    """
    if litres_per_hour <= 0 or price_per_litre <= 0:
        raise ValueError("litres_per_hour and price_per_litre must be > 0")

    total_outage_hours = sum(hours_without_power)
    total_litres = total_outage_hours * litres_per_hour
    total_cost = total_litres * price_per_litre

    return round(total_cost, 2)

# Expected outputttttt#####
if __name__ == "__main__":

    summary = power_summary(
        Monday=5,
        Tuesday=10,
        Wednesday='unknown',
        Thursday=8,
        Friday=14
    )
    # Warning: unknown is not a valid number for Wednesday, skipping.

    # Get outage hours for fuel calculation
    outage_hours = [summary[d]["outage"] for d in summary]

    cost = fuel_cost(outage_hours) # litres_per_hour=0.8, price_per_litre=1200
    print(f"Estimated fuel cost: ₦{cost}") # Expected: ₦55296.0