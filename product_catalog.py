from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
print(products[:5])
# This prints the first five elements.

# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)
    # This adds the customer preferences to the end of the list.
    response = input("Do you want to add another preference? (Y/N): ").upper()
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences = set(customer_preferences) 
# using set() converts all the elements in the customer_preferences list


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted = []
for product in products:
    product["tags"] = set(product["tags"])
    converted.append(product)
#This loop goes through every element in products, then converts the tags to sets.



# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags & customer_tags)
# This function takes the arguments product_tags and customer_tags then compares them and returns the number of matches.



# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    recommended = []

    for product in products:
        matches = count_matches(product["tags"], customer_tags)
        recommended.append((product["name"], matches))

    recommended.sort(key=lambda x: x[1], reverse=True)
    return recommended
        
# The loop goes through each element in products to see what matches are made, then adds them to a list that will hold the results.

# TODO: Step 7 - Call your function and print the results
results = recommend_products(converted, customer_preferences)

print("\nRecommended Products:")
for name, score in results:
    print(f"{name}: {score} matching tags")
#This will print the results 


# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# The core operations used in this project include loops, sets, set intersections, and sorting. 
# The loops go through each customer and collects their preferences, and it iterates through each element 
# in the catalog. Using this allows the program to see how well the product fits the interest of the customer, 
# one at a time. The customer preferences and item tags are held in sets, that automatically get rid of 
# duplicate values and allows the program to compare faster than lists. The most helpful operation of the 
# program is the set intersection operation which allows us to see the tags that match between the items and 
# the customers. The program would compare the tags for both the items and customers, and at every intersection 
# of the two, the list of recommended items would be appended with that item. The total number of recommended 
# items is calculated using the length of that list. The sort operation was kind of the last operation used to 
# organize the items with the most matches come first. 
# 2. How might this code change if you had 1000+ products?
# If the code changed to have more than 1000 products, 
# the structure of the code would not change mutch, but the same can not be said for the performance. 
# Sicne the program itterates through every element in the list, having to repeat that process would cause it to 
# be very slow, and unnecessary when you can have more efficient solutions like a database.
