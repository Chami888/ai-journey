clinics = "Lakeside Family Clinic"
providers = 12
message_per_day = 300
minutes_per_message = 2.5
is_open_Saturday = False

print(type(clinics), type(providers), type(message_per_day), type(minutes_per_message), type(is_open_Saturday))

hours = message_per_day * minutes_per_message / 60
print(f"{clinics} spend {hours:.1f} staff-hours per day on sorting messages.")