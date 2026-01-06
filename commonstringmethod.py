#UPPER ()

my_str = 'hello world'
uppercase_my_str = my_str .upper()

print(uppercase_my_str)

#LOWERCASE()

lowercase_my_str = my_str.lower()
print(lowercase_my_str)

#STRIP()

trimmed_my_str = my_str.strip()
print(trimmed_my_str)

#REPLACE(OLD,NEW)

replace_my_str = my_str.replace('hello','Good Morning')
print(replace_my_str)

#SPLIT(SEPARATOR)

split_words = my_str.split()
print(split_words)

my_str = 'Toyota Isuzu  Tohatsu Mahindra'

split_words = my_str.split()
print(split_words)


room = 'Otino Stanley Nimrod '
split_words = room.split()
print(split_words)

#JOIN (ITERABLE)

my_list = ['hello','world']

joined_my_str = ' ' .join(my_list)
print(joined_my_str)

cars = ['Nissan','Honda','Suzuki']
joined_my_str = ' ' . join(cars)

print(joined_my_str)


#STARTWITH(PREFIX)

my_str = 'hello world'
start_with_hello = my_str.startswith('hello')
print(start_with_hello)

name = 'Shawin'
print(name.startswith('S'))

#ENDSWITH(SUFFIX)

my_str = 'hello world'
ends_with_world = my_str.endswith('world')
print(ends_with_world)

print(my_str.endswith('d'))


#FIND(SUBSTRING)

my_str = 'hello world'
world_index = my_str.find('world')
print(world_index)

print(my_str.find('hello'))
print(my_str.find(' world'))

#COUNT(SUBSTRING)

my_str = 'hello world'
o_count = my_str.count('o')
print(o_count)

print(my_str.count('l'))
print(my_str.count('d'))

#CAPITALIZE()
my_str ='hello world'
capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)

print(my_str.capitalize())

#ISUPPER()

my_str = 'hello world '
is_all_upper = my_str.isupper()
print(is_all_upper)

print(my_str.isupper())

#ISLOWER()

my_str =' hello world '
is_all_lower = my_str.islower()
print(is_all_lower)

print(my_str.islower())


#TITLE()

my_str = 'hello world '
title_case_my_str = my_str.title()
print(title_case_my_str)

print(my_str.title())