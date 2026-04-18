# ============================================================
# LISTS vs DICTIONARIES in Python - Key Differences Explained
# ============================================================

# ──────────────────────────────────────────────────────────────
# 1. CREATION
# ──────────────────────────────────────────────────────────────
my_list = [10, 20, 30, 40, 50]                          # Ordered collection of values
my_dict = {"name": "Dushan", "age": 22, "city": "Colombo"}  # Key-value pairs

print("=== 1. CREATION ===")
print(f"List : {my_list}")
print(f"Dict : {my_dict}\n")


# ──────────────────────────────────────────────────────────────
# 2. ACCESSING ELEMENTS
# ──────────────────────────────────────────────────────────────
print("=== 2. ACCESSING ELEMENTS ===")
print(f"List - by index  : my_list[2]        → {my_list[2]}")
print(f"Dict - by key    : my_dict['name']   → {my_dict['name']}\n")


# ──────────────────────────────────────────────────────────────
# 3. MUTABILITY (both are mutable)
# ──────────────────────────────────────────────────────────────
print("=== 3. MUTABILITY ===")
my_list[0] = 99
my_dict["age"] = 23

print(f"List after update : {my_list}")
print(f"Dict after update : {my_dict}\n")


# ──────────────────────────────────────────────────────────────
# 4. ADDING ELEMENTS
# ──────────────────────────────────────────────────────────────
print("=== 4. ADDING ELEMENTS ===")
my_list.append(60)
my_dict["university"] = "USJ"

print(f"List after append : {my_list}")
print(f"Dict after add    : {my_dict}\n")


# ──────────────────────────────────────────────────────────────
# 5. REMOVING ELEMENTS
# ──────────────────────────────────────────────────────────────
print("=== 5. REMOVING ELEMENTS ===")
my_list.remove(99)
del my_dict["city"]

print(f"List after remove : {my_list}")
print(f"Dict after del    : {my_dict}\n")


# ──────────────────────────────────────────────────────────────
# 6. SEARCHING / MEMBERSHIP CHECK
# ──────────────────────────────────────────────────────────────
print("=== 6. MEMBERSHIP CHECK ===")
print(f"20 in list           : {20 in my_list}")           # checks values
print(f"'name' in dict       : {'name' in my_dict}")       # checks keys
print(f"'Dushan' in dict     : {'Dushan' in my_dict}")     # values NOT checked by 'in'
print(f"'Dushan' in dict values : {'Dushan' in my_dict.values()}\n")


# ──────────────────────────────────────────────────────────────
# 7. ITERATION
# ──────────────────────────────────────────────────────────────
print("=== 7. ITERATION ===")
print("List items:")
for item in my_list:
    print(f"  {item}")

print("Dict key-value pairs:")
for key, value in my_dict.items():
    print(f"  {key} → {value}")
print()


# ──────────────────────────────────────────────────────────────
# 8. USEFUL METHODS
# ──────────────────────────────────────────────────────────────
print("=== 8. USEFUL METHODS ===")

# List methods
print(f"List length   : {len(my_list)}")
print(f"List sorted   : {sorted(my_list)}")
print(f"List reversed : {list(reversed(my_list))}")
print(f"List count(20): {my_list.count(20)}")

# Dict methods
print(f"Dict keys     : {list(my_dict.keys())}")
print(f"Dict values   : {list(my_dict.values())}")
print(f"Dict get()    : {my_dict.get('name', 'Not Found')}")
print()


# ──────────────────────────────────────────────────────────────
# 9. NESTING
# ──────────────────────────────────────────────────────────────
print("=== 9. NESTING ===")
nested_list = [[1, 2], [3, 4], [5, 6]]
nested_dict = {
    "student": {"name": "Dushan", "grades": [85, 90, 78]}
}
print(f"Nested List [1][0]              : {nested_list[1][0]}")
print(f"Nested Dict student name        : {nested_dict['student']['name']}")
print(f"Nested Dict student first grade : {nested_dict['student']['grades'][0]}")
print()


# ──────────────────────────────────────────────────────────────
# 10. SUMMARY TABLE
# ──────────────────────────────────────────────────────────────
print("=== 10. SUMMARY TABLE ===")
summary = {
    "Feature"       : ["Ordered",   "Indexed by",  "Allows Duplicates", "Use Case"],
    "List"          : ["Yes",       "Integer index","Yes",               "Sequences of items"],
    "Dictionary"    : ["Yes(3.7+)", "Custom key",  "Keys: No, Val: Yes","Labelled/mapped data"],
}

col_w = 22
print(f"{'Feature':<{col_w}} {'List':<{col_w}} {'Dictionary':<{col_w}}")
print("-" * col_w * 3)
for i in range(len(summary["Feature"])):
    print(f"{summary['Feature'][i]:<{col_w}} {summary['List'][i]:<{col_w}} {summary['Dictionary'][i]:<{col_w}}")