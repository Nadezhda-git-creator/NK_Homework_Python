from address import Address
from mailing import Mailing

to_addr = Address("101000", "Moscow", "Tverskaya street", "7", "apt. 12")
from_addr = Address(
    "197022", "Saint Petersburg", "Beryozovaya Alleya", "2", "apt. 12")

my_mailing = Mailing(to_addr, from_addr, "200", "124567123")

print(my_mailing)
