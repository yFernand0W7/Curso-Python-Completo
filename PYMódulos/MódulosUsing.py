import datetime

print(type(datetime))

data = datetime.datetime(2025,9,4,19,52,7)
print(data)

from datetime import datetime

data = datetime(2025,9,4,19,52,7)
print(data)

import random

print(random.randrange(10,100))

from random import randrange as num_aleatorio

teste = num_aleatorio(0,100)
print(teste)