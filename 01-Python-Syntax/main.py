# Indentation refers to the spaces at the beginning of a code line.
# Where in other programming languages the indentation in code is for readability only, the indentation in Python is very important
# Python uses indentation to indicate a block of code.

if 5 > 2:
    print("Five is greater than two!")


# Python will give you an error if you skip the indentation:

# if 4 > 2:
# print("Four is greater than two!")

# The number of spaces is up to you as a programmer, the most common use is four, but it has to be at least one.

if 6 > 2:
 print("Six is greater than two!")
 if 5 > 2:
    print("Five is also greater than two!")


# You have to use the same number of spaces in the same block of code, otherwise Python will give you an error:

# if 5 > 2:
#    print("Five is greater than two!")
#         print("Five is still greater than two!")





# -------------------------------------------------------------------------------------------------------------
#  Python Statements -------------------------------------------------------------------------------------------------------------
#

# A computer program is a list of "instructions" to be "executed" by a computer.
# In a programming language, these programming instructions are called statements.

print("Python is fun!")

# Many Statements 

# Most Python programs contains many statements. The Statements are executed one by one, in the same order as they are written in the program.

print("Hello World!")
print("Have a good day!")
print("Learning Python is fun!")

# However, if you put two statements on the same line without a separator (newline or ;), Python will give an error:

# print("Hello Python Learners!") print("Hello Guys!")


