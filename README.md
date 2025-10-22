Question,Concise Answer,Key Concepts:
1. How do you open and write to a file in Python? 
->You use the built-in open() function with the file name and the desired mode , and then use the file object's .write() method.

2. What are common file modes? 
->Common modes include 'r' (read), 'w' (write/overwrite), 'a' (append), 'r+' (read/write), and binary modes like 'rb' or 'wb'.

3. What's the use of .strip()?
->The .strip() string method is used to remove leading (beginning) and trailing (end) whitespace, including spaces, tabs, and newline characters (\n). This is often used when reading lines from a file.

4. How do lists work in Python? 
->Lists are ordered, mutable (changeable) sequences of items. They can store elements of different data types (heterogeneous) and are defined using square brackets ([]).

5. What is the difference between append() and insert()? 
->.append(item) adds the item to the very end of the list. .insert(index, item) adds the item at a specific position defined by the index.

6. How can you remove elements from a list? 
->You can use the .pop(index) method (removes by index and returns the item), the .remove(value) method (removes the first instance of a value), or the del keyword (removes by index or slices).

7. What are context managers (with statement)? 
->Context managers (used via the with statement) automatically handle the setup and teardown of resources. For files, with open(...) ensures the file's .close() method is automatically called, even if errors occur.

8. How do you loop through a file line by line? 
->You can simply iterate over the file object itself in a for loop , as the file object is an iterable.

9. What is a data structure? 
->A data structure is a specialized format for organizing, processing, retrieving, and storing data effectively. Examples in Python include lists, dictionaries, tuples, and sets."

10. What happens if the file doesn't exist? 
->If you open a file in 'r' (read) mode and the file doesn't exist, Python raises a FileNotFoundError. If you open it in 'w' (write) or 'a' (append) mode, Python will automatically create the file for you.