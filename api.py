import requests

response = requests.get("https://api.github.com")

print("Status Code:", response.status_code)
print("Response JSON:", response.json())

import matplotlib.pyplot as plt
"""matplotlib is the full library, pyplot is the part used for plotting graphs
as plt- is just a nickname we give it, a parameter/variable """

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.title("Simple Line Graph")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()