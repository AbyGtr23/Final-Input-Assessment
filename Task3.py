#Task 3

# Simulat data streams 
stream1 = [101, "102", None, "abc", 103]
stream2 = [104, "105", "error", None, 101]

# Set to store unique IDs
set1 = set()

# Error log list
error_log = []

#try and except for first stream
for i in stream1:
    try:
        value = int(i)
        set1.add(value)
    except:
        error_log.append(i)

#try and except for second stream
for item in stream2:
    try:
        value = int(item)
        set1.add(value)
    except:
        error_log.append(item)

# Final output
print("Cleaned Set:", set1)
print("Error Log:", error_log)