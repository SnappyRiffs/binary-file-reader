def main():
	array = []
	for i in range(100):
		array.append(i)
	# Data to write to the binary file
	data = bytes(array)

	# Open the file in binary write mode
	with open("my_binary_file.bin", "wb") as file:
		# Write the data to the file
		file.write(data)


if __name__ == "__main__":
	main()
