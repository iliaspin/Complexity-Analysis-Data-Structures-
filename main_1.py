import time #Βιβλιοθήκη για χρονομέτρηση εκτέλεσης του κώδικα
from collections import deque #Βιβλιοθήκη για χρήση της δομής Deque

def simulate_queue_list(n): #Υλοποίηση ουράς με απλή λίστα
    ls = [] #αρχικοποίηση λίστας
    for i in range(n): #εισαγωγή στοιχείων στην ουρά 
        ls.append(n)
    for i in range(n): #εξαγωγή στοιχείων της ουράς
        ls.pop(0)
    
        
def simulate_queue_deque(n): #Υλοποίηση ουράς με collections.deque 
    ls = deque([]) #αρχικοποίηση λίστας (deque)
    for i in range(n): #εισαγωγή στοιχείων στην ουρά 
        ls.append(n)
    for i in range(n): #εξαγωγή στοιχείων της ουράς
        ls.popleft()
    
n = int(input("Enter n: ")) #είσοδος των n στοιχείων που θα εισαχθούν και θα εξαχθούν απο τις ουρές

#basic list method

start_1 = time.perf_counter() #αρχή χρονομέτρησης 
simulate_queue_list(n) #υλοποίηση της πρώτης μεθόδου με κλήση της 1ης συνάρτησης
end_1 = time.perf_counter() #τέλος χρονομέτρησης 
print("Elapsed time (basic list method):", (end_1-start_1)*1000, "ms") #εκτύπωση του χρόνου εκτέλεσης σε ms

#collections.deque method

start_2 = time.perf_counter()
simulate_queue_deque(n) #υλοποίηση της δεύτερης μεθόδου με κλήση της 2ης συνάρτησης
end_2 = time.perf_counter()
print("Elpsed time (collections.deque method):", (end_2-start_2)*1000, "ms")