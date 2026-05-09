# print("Hello Dhoni")

servers=["web01", "sweb-2", "api-1", "db-1","api-1"]
# print(servers[-2]) #prints second to last element

# print(servers[1:3]) #slicing

print(servers.index("api-1")) # will return the index of the first occurrence of the element

print(servers.count("api-1")) # will return the number of occurrences of the element

servers.sort() # will sort the list in ascending order
print(servers)

servers.reverse() # will reverse the order of the list
print(servers)

#adding array to list
servers.append(["maddy", "dhoni"]) # will add the array as a single element to the list
print(servers)

#appending to list
servers.append("web-3") # will be added to the end of the list
# print(servers)

#to add an element at a specific index
servers.insert(2, "web-4") # will be added at index 2 and the rest of the elements will be shifted to the right
# print(servers)

#To add the new list to the existing list
servers.extend(["web-5", "web-6"]) # will add the new list to the existing list
# print(servers)

#removeing an element from the list
servers.remove("web-4") # will remove the first occurrence of the element
# print(servers)

#to remove last item from the list

servers.pop() # will remove the last item from the list
# print(servers)

servers.clear() # will remove all the items from the list
# print(servers)

