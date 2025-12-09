def gb_to_mb(gb):
    return gb * 1024

def mb_to_kb(mb):
    return mb * 1024

gb = float(input("Enter data size in gigabytes: "))

mb = gb_to_mb(gb)
kb = mb_to_kb(mb)

print(f"\nData size:")
print(f"Gigabytes: {gb} GB")
print(f"Megabytes: {mb} MB")
print(f"Kilobytes: {kb} KB")