import time #Βιβλιοθήκη για χρονομέτρηση εκτέλεσης του κώδικα
from load_words import load_words #Προσθήκη της συνάρτησης load_words απο αρχείο στον ίδιο φάκελο
def count_with_words(words):
    ls = load_words("AesopMyths.html", words) #κλήση της έτοιμης συνάρτησης με ορίσματα το αρχείο και τις λέξεις που θα μετρηθούν
    unique_words = [] #αρχικοποίηση της λίστας με τις μοναδικές λέξεις
    count = [] #αρχικοποίηση της παράλληλης λίστας με τον αριθμό εμφάνισης των μοναδικών λέξεων
    for word in ls: #προσπέλαση του πίνακα με τις λέξεις του αρχείου
        if word not in unique_words: #εάν η λέξη δεν υπάρχει στον πίνακα με τις μοναδικές λέξεις την προσθέτει 
            unique_words.append(word)
            count.append(1) #θέτει τον αριθμό εμφάνισης =1
        else:
            x = unique_words.index(word) #ψάχνει την θέση της ήδη υπάρχουσας λέξης
            count[x]+=1  #αυξάνει τον αριθμό εμφάνισης κατά 1

def count_with_dict(words): 
    ls = load_words("AesopMyths.html", words)
    unique_words = dict() #αρχικοποίηση του λεξικού που θα είναι αποθηκευμένες οι μοναδικές λέξεις και ο αριθμός εμφάνισης
    for word in ls:
        if word not in unique_words: #εάν η λέξη δεν υπάρχει στον πίνακα με τις μοναδικές λέξεις την τοποθετεί με value 1
            unique_words.update({word:1})
        else:
            unique_words[word]+=1 #εάν η λέξη ήδη υπάρχει στον πίνακα με τις μοναδικές λέξεις αυξάνει το value κατά 1


n = int(input("Enter n: ")) #είσοδος των n λέξεων που θα μετρηθούν

#list method

start_1 = time.perf_counter() #αρχή χρονομέτρησης 
count_with_words(n) #υλοποίηση της πρώτης μεθόδου με κλήση της 1ης συνάρτησης
end_1 = time.perf_counter() #τέλος χρονομέτρησης 
print("Elapsed time (list method):", (end_1-start_1)*1000, "ms") #εκτύπωση του χρόνου εκτέλεσης σε ms

#dictionary method

start_2 = time.perf_counter()
count_with_dict(n) #υλοποίηση της δεύτερης μεθόδου με κλήση της 2ης συνάρτησης
end_2 = time.perf_counter()
print("Elpsed time (dictionary method):", (end_2-start_2)*1000, "ms")

