instance ={
    "id": "0000001",
    "state": "running",
    "public_ip": "192.168.1.1",
    "private_ip": "10.0.0.1",
    "vpc":{
        "cidr": "102.34.321",
        "nat": "yes",
        "subnet": ["10.122.23.11","10.122.23.12"]
    }
}

#print 1st array element of subnet
print(instance["vpc"]["subnet"][0]) # will print the first element of the

print(instance["vpc"])

print(instance);
#fetching the id of the instance
print(instance["id"])

#get method will return the value of the key if it exists, otherwise it will return None
print(instance.get("id"))

# Add region to the instance
instance["region"] = "us-east-1"
print(instance)

#updating the state of the instancex
instance["state"] = "stopped"
print(instance)
#using update method to update the state of the instance
instance.update({"state": "terminated"})
print(instance)


#remove the public_ip from the instance
del instance["public_ip"]
print(instance)

