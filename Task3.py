def merge_data(stream1, stream2):

    cleaned_ids = set()      
    error_log = []           
    failed_attempts = 0

    combined_stream = list(stream1) + list(stream2)

    for item in combined_stream:
        try:
            if item is None:
                raise ValueError("None value found")

            cleaned_id = int(item)

            cleaned_ids.add(cleaned_id)

        except Exception as e:
            failed_attempts += 1
            error_log.append(f"Invalid input: {item}")

    return cleaned_ids, error_log, failed_attempts


stream1 = [101, "102", None, "abc", 105]
stream2 = {106, "107", None, "10x", 105}

final_set, errors, failed = merge_data(stream1, stream2)

print("Cleaned Unique IDs:", final_set)
print("Error Log:", errors)
print("Total Failed Attempts:", failed)