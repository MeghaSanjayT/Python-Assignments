# Example 1: Integer (Immutable)

a = 10
b = 10

# Both variables refer to the same integer object.
# Python reuses the integer object in this case.
# Hence, both IDs are the same.

print(id(a))
print(id(b))
