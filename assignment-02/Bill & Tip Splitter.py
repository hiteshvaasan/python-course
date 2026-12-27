# Bill & Tip Splitter/27-12-2026/Assignment-02

print("=== Bill & Tip Splitter ===")

# 1. Inputs from user
restaurant_name = input("Enter Restaurant Name: ")
bill = float(input("Total bill amount (₹): "))
tip_percent = float(input("Tip percentage (e.g. 10): "))
people = int(input("Number of people: "))

# 2. Process - Calculation part
tip_amount = bill * tip_percent / 100
gst = bill * 0.05 # 5% gst
total = bill + tip_amount + gst
per_person = total / people


# 3. Output -  Final Bill Details
tip_label = f"Tip ({tip_percent:g}%)"     
print("-" * 32)
print("\t  FINAL BILL")
print("-" * 32)

print(f"{'Restaurant Name':<15}: {restaurant_name}")
print(f"{'Bill':<15}: ₹{bill:,.2f}")       
print(f"{tip_label:<15}: ₹{tip_amount:,.2f}")
print(f"{'Gst(5%)':<15}: ₹{gst:,.2f}")

print(f"{'Total':<15}: ₹{total:,.2f}")
print("-" * 32)
print(f"Split {people} ways: ₹{per_person:,.2f} per person")
