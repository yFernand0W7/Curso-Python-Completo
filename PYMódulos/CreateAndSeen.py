import sys
print(sys.__doc__)

import teste
print(teste.__doc__)

from teste import MyFunc
print(MyFunc.__doc__)