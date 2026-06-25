# Lists are a collection of items which are ordered. It could be a Int list, String list or a mized list
# Lists are ordered, mutable and allows duplicate values. Lists are defined using square brackets [] with items separated by commas.
# Unlike Strings, lists are mutable

amazon_cart = ['laptop', 'headphones', 'mouse', 'keyboard', 'monitor'];

print (amazon_cart[0]); #gives laptop

#lists slicing
print (amazon_cart[0:3]); #gives laptop, headphones

#Whenever slicing on lists takes place it creates a new copy of list and does not modify the original list
print ("\nPart-2")
flipkart_cart = amazon_cart[:] # here we are actually copying the whole list to another location or we can use .copy()
flipkart_cart[0] = "headphones"
print (amazon_cart)
print (flipkart_cart)

print ("\nPart-3")
new_cart = amazon_cart # here we are actually passing the address of the old list, 
                       # and not copying and storing the list in new location.
new_cart[0] = "PC" # lists are mutable, unlike strings which are immutable.
print (amazon_cart) # notice that the old list is also modified.
print (new_cart)

print ("\nPart-4")
my_list = [1,2,3]
bonus = my_list + [5]
my_list[0] = 'z'
print (my_list)
print (bonus)