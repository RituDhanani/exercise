import math

values = [56.2, float('NaN'), 51.7, 55.3, 52.5, float('NaN'), 47.8]

result = [val for val in values if not math.isnan(val)]
print(result)
