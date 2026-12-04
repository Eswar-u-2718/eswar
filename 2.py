def calculate_bill(units):
bill = 0
if units &lt;= 100:
bill = units * 1.50
elif units &lt;= 200:
bill = 100 * 1.50 + (units - 100) * 2.50
elif units &lt;= 500:
bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00
else:
bill = (100 * 1.50) + (100 * 2.50) + (300 * 4.00) + (units - 500) * 6.00
return bill
n = int(input(&quot;Enter number of customers: &quot;))
for i in range(1, n + 1):
print(f&quot;\nCustomer {i}&quot;)
name = input(&quot;Enter customer name: &quot;)
units = float(input(&quot;Enter units consumed: &quot;))
bill = calculate_bill(units)
print(&quot;Customer Name :&quot;, name)
print(&quot;Units :&quot;, units)
print(&quot;Bill Amount : Rs.&quot;, round(bill, 2))
