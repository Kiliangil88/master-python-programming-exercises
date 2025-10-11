# Complete the function to return how many hours and minutes are displayed on the 24h digital clock
def digital_clock(n):
  total_hours = (n // 60) % 24
  minutes_left = n % 60
  return total_hours, minutes_left

# Invoke the function with any integer (minutes after midnight)
print(digital_clock(150))
