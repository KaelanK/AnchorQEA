#skipping a lot, writing down little things that I use very little or have never seen before


s = "abcdefghijk"
s[0:] #whole thing 'abcdefghijk'
s[:3] #first 3 characters 'abc'
s[3:6] #characted at 3rd index through 6th index 'def'

nest = [1, 2, [3, 4]]

print(nest[2][1]) #you can nest lists, first being index of the list and second being the index of the nested list

nest2 = [1, 2, 3, [4, 5, ['target']]]

print(nest2[3][2][0]) #target is a list in and of itself, requiring the 0 index

#Dictionaries

d = {'key1':'value', 'key2':123}

d['key1'] # = 'value"

d = {'k1':[1, 2, 3]}

d['k1'][1] # = 2  grab list using key and then index of list

d = {'k1':{'innerkey':[1, 2, 3]}}

d['k1']['innerkey'][1] # use key to find first dictionary, use second key to find list, then insert index to find value

my_list = [1, 2, 3] #list

t = (1, 2, 3) #tuple, immutable, do not support item assignment, used to limit user

#Sets
my_set = {1, 1, 1, 2, 2, 2, 3, 3, 3} #only use unique elements, adding an element does not throw error but also won't change it
print(my_set)

loost = list(range(10)) #quickly make simple 0-9 list
print(loost)

z = 2**2 #exponents
print(z)

setcubed = [num**3 for num in my_set] #list comprehension (operation) for (item) in (list)
print(setcubed)

def func(num):
    """
    THIS IS A DOCSTRING, for stating the purpose of function, times by 2
    """
    num = num * 2
    return num

#Map Applies a function or lambda to every item in a list

seq = [1, 2, 3, 4, 5]

map(func, seq) #puts outputs in memory

g = list(map(func, seq)) #puts outputs in list
print(g)

#simplifying further using lambdas
t = lambda var:var*2 #possible to call
g = list(map(lambda num:num*3, seq))
print(g)

#filter, uses a function or lambda to "filter" the list

g = list(filter(lambda num: num%2 == 0, seq))
print(g)

#methods
s = 'hello my name is Sam' #string methods
s.lower() #move everything to lower case or .upper() to move all to upper

s.split() #splits string by spaces and put them in a list, can also use to split on character or even a string

tweet = 'Go Sports! #Sports'
tweet.split('#')[1] # = 'Sports'

d = {'k1':1, 'k2':2}
d.keys() # = dict_keys(['k1', 'k2'])
d.items() # = dict_items([('k1', 1), ('k2', 2)])
d.values() # = dict_values([1, 2]) #don't retain order

lst = [1, 2, 3]
lst.pop() #lst = [1, 2], can also pop at any index

#in operator
'x' in [1, 2, 3] #False
'x' in ['x', 'y', 'z'] #True

#tuple unpacking
x = [(1, 2), (3, 4), (5, 6)]
for item in x:
    print(item) # = (1, 2), (3, 4), (5, 6)

for a, b in x:
    print(a) # = 1, 3, 5
    print(b) # = 2, 4, 6

planet = "Earth"
diameter = 12742
print("The diameter of {} is {} kilometers.".format(planet, diameter)) #format can be used to put variables into {} spaces

lst = [1,2,[3,4],[5,[100,200,['hello']],23,11],1,7]
target = lst[3][1][2][0] #hello

d = {'k1':[1,2,3,{'tricky':['oh','man','inception',{'target':[1,2,3,'hello']}]}]}
target = d["k1"][3]["tricky"][3]["target"][3] #hello key1 -> list index -> key1 -> list index -> key1 -> list index

def grabDomain(email):
    return email.split("@")[-1]    #negative indexing grabs the last element of the split

email = "user@domain.com"
print(grabDomain(email)) #domain.com




