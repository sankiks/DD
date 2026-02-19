
class cipher:
    def __init__(self)->None:
        self._SPECIAL_CHARS_ = ['!','”', '#', '€','%','&','/','(',')',',','.', '-','_', '@','$']


    def sw_cipher(self, word:str)->str:
        #no reverse word if palindrome same anyway
        #reverse word if repeated leters and not palindrome
        #if all letters are unique shift left
        #highest rule take prio if multiple conditions are met
        #if empty retun unchanges
        #if None return None
        #only alphapetic order are transformed
        #keep casting no change to upper or lower

        if word is None:
            return None
        if not word:
            return word
        if(len(word)==1):
            return word
        if(any(c.isdigit() for c in word)):
            return word
        if any (c in self._SPECIAL_CHARS_ for c in word):
            return word

        if(if_palindrome(word)):
            return word
        
        if(if_repeated_letter(word)):
            return word[::-1]
    
        return word[1:]+word[:1] 
        

def if_palindrome(word:str)->bool:
    return (word[::-1]).casefold()==word.casefold()

def if_repeated_letter(word:str)-> bool:
    return not(len(word)==len(set(word)))

