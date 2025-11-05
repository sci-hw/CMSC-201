"""
"r" → read only

"w" → write (overwrites or creates a file)

"a" → append (adds to the end of the file)
"""

my_file = open("test.txt", "w")
my_file.write("Hello world!")
my_file.close()

my_file = open("test.txt", "r")

my_file = open("test.txt", "w")
my_file.write("Goodbye!")
my_file.close()
