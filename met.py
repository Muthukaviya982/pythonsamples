class StringReverser:
    def reversemethod(self, sentence):
        words = sentence.split() #split the sentence into words
        words = words[::-1] #reverse the list of words
        return' '.join(words) #join the words back into a string
    
#Example usage
reverser = StringReverser()#create an object for the class StringReverser                 
s = input("enter the string:")
result = reverser.reversemethod(s)#call the method reverse_words
print(result)
