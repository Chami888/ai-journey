# No-show cost calculator for Lakeside Family Clinic

CLINICAL_DAYS_PER_YEAR = 250

# 1. Ask for  the inputs(input() always returns a string)
appointment_text = input("Appointments per day: ")
rate_text = input("no-show rate (%): ")
revenue_text = input("Average revenue per appointment ($): ")

# 2. Convert the inputs to numbers
appointments = int(appointment_text)
no_show_rate = float(rate_text) / 100  # Convert percentage to decimal
average_revenue = float(revenue_text)

# 3. Calculate the number of no-shows per day
no_shows_per_day = appointments * no_show_rate
daily_cost = no_shows_per_day * average_revenue
annual_cost = daily_cost * CLINICAL_DAYS_PER_YEAR

# 4. Decide the label
if no_show_rate < 5:
    label = "good"
elif no_show_rate <= 10:
    label = "watch"
else:
    label = "act now"

# 5. Print the results
print()
print(f"No-shows per day: {no_shows_per_day:.1f}")
print(f"Daily cost: ${daily_cost:.2f}")
print(f"Annual cost: ${annual_cost:.2f} ({CLINICAL_DAYS_PER_YEAR} clinical days)")
print(f"Rate status: {label}")
      