#1
def find_six_times_digit_sum():
  
  results=[]
  n=10
  while n<=99:
    tens=n//10
    ones=n%10
    digit_sum=tens+ones

    if n==2 * digit_sum * 3:
      results.append(n)
    n += 1
  return results


def find_increasing_three_digit():
  
  results=[]
  n=100
  while n<=999:
    hundreds=n//100
    tens=(n // 10)%10
    ones=n%10

    if hundreds<tens<ones:
      results.append(n)
    n += 1
  return results


def find_smallest_quadruple_reverse():
  """Finds the smallest positive integer n where reversed(n)==4 * n."""
  n=1
  while True:
    # Reverse the digits of n using a nested while loop
    temp=n
    reversed_n=0
    while temp>0:
      digit=temp % 10
      reversed_n=(reversed_n * 10) + digit
      temp //= 10

    if reversed_n==4 * n:
      return n
    n += 1


def is_harshad(n):
  """Determines whether a positive integer n is divisible by the sum of its digits."""
  if n<=0:
    return False

  temp=n
  digit_sum=0
  while temp>0:
    digit_sum += temp % 10
    temp //= 10

  return n % digit_sum==0


def find_sum_equals_product_pairs():
  """Returns all ordered pairs (a, b) in [1, 100] where a + b == a * b."""
  results=[]
  a=1
  while a<=100:
    b=1
    while b<=100:
      if a + b==a * b:
        results.append((a, b))
      b += 1
    a += 1
  return results


if __name__ == "__main__":
  print("1. Two-digit numbers where n==2 * (digit sum) * 3:")
  print(f"   {find_six_times_digit_sum()}\n")

  print("2. Three-digit numbers with strictly increasing digits:")
  increasing_nums = find_increasing_three_digit()
  print(
      f"   Found {len(increasing_nums)} numbers: {increasing_nums[:10]} ..."
      f" {increasing_nums[-5:]}\n"
  )

  print("3. Smallest positive integer where reverse(n) == 4 * n:")
  print(f"   {find_smallest_quadruple_reverse()}\n")

  print("4. Harshad number checks:")
  test_cases = [18, 19, 1729, 21]
  i = 0
  while i < len(test_cases):
    num = test_cases[i]
    print(f"   Is {num} a Harshad number? {is_harshad(num)}")
    i += 1
  print()

  print("5. Ordered pairs (a, b) in [1, 100] where a + b == a * b:")
  print(f"   {find_sum_equals_product_pairs()}")
