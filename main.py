import os
import time
import makebin
import string

makebin.main()

def find_files(directory, extension):
    results = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(extension):
                results.append(os.path.join(root, file))  # Full path
    return results

file_list = find_files('./', '.bin')
file_list += find_files('./', '.dat')
print(file_list)
print()

count = 0
delay = 0.005

# Clear previous contents
with open("binaries.txt", "w") as f:
    pass

# Open for appending
with open("binaries.txt", "a") as f:
    for i in file_list:
        with open(i, "rb") as file:
            # Write file header
            f.write(f"--- File: {i} ---\n")

            print(f"Reading file: {i}")
            data = file.read(1)
            counter = 1

            while data:
                print(f"Reading byte {counter} of file '{i}'")
                time.sleep(delay)

                byte_repr = repr(data)
                byte_value = int.from_bytes(data, byteorder='big')

                # Decode value
                if 32 <= byte_value <= 126:
                    char_repr = chr(byte_value)
                    if char_repr in string.digits:
                        decoded = f"{char_repr}"
                    else:
                        decoded = f"'{char_repr}'"
                elif byte_value == 10:
                    decoded = "'\\n'"
                elif byte_value == 13:
                    decoded = "'\\r'"
                elif byte_value == 9:
                    decoded = "'\\t'"
                else:
                    decoded = "non-printable"

                line = f"{byte_repr} -> {byte_value} -> {decoded}\n"

                print("Appending byte to file binaries.txt")
                print("Data:", line.strip())

                f.write(line)
                time.sleep(delay)

                counter += 1
                data = file.read(1)
                time.sleep(delay)

            # Add separator between files
            f.write("\n")
            count += 1
            print(f"Finished reading {count} files out of {len(file_list)}\n")
