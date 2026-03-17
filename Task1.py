original_list = [" 23.5 ", "low", " 45.0", "HIGH ", "30.2"]

clean = []  # cleaning the list

for value in original_list:
    cleaned = value.strip().lower()
    
    try:    # converting the string into decimal numbers
        num = float(cleaned)
        clean.append(num)
    except ValueError:
        pass

print("Original List:", original_list)
print("\nClean Numeric Values:", clean)