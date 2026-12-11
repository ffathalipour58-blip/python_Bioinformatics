def calculate_average_ph(ph_list):
    total = sum(ph_list)
    average = total / len(ph_list)
    return average

ph_values = [7.0, 7.2, 8.5, 7.8]

avg_ph = calculate_average_ph(ph_values)

print("The average pH of the samples is:", avg_ph)