samples = ["Spirulina_control", "Spirulina_low_light", "Spirulina_high_salt", "Spirulina_high_temp"]

for sample in samples:
    print("Sample name:", sample)
    print("Length of name:", len(sample))

print("---")

for sample in samples:
    if "high" in sample:
        print("This sample has high stress:", sample)