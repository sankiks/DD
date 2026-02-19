
class rovar:

    def __init__(self) -> None:
        self._LOWER_CONSTANTS = "bcdfghjklmnpqrstvwxz"
        self._UPPER_CONSTANTS = "BCDFGHJKLMNPQRSTVWXZ"
 
    def enrove(self, normal: str)-> str:
        '''
        Encode the string in rovarspraket.
        Args:
            normal (str): Normal string
        Returns:
            (str) Encoded String
        '''
        if normal is None:
            return None
        
        encoded = []
        for char in normal:
            if char in self._LOWER_CONSTANTS:
                encoded.append(char + 'o' + char)
            elif char in self._UPPER_CONSTANTS:
                encoded.append(char + 'o' + char)
            else:
                encoded.append(char)
        return ''.join(encoded)
 
    def derove(self, rov:str)->str:
        """ 
            Decode a string from rovarspraket.
            Args:
                normal (str): Encoded string
            Returns:
                (str) Normal string
        """
        if rov is None:
            return None
        
        if not rov:
            return rov
        str=""
        i=0
        #Removed the 2 for loops and modified the derove to be able to check per index step wise. 
        # Is case insensetive and can handle arguments like bOb, boB,Bob, BoboBoB etc
        # Can handle numbers and special characters
        while i < len(rov):

            if(rov[i].lower() in self._LOWER_CONSTANTS and i+2 < len(rov) and (rov[i+1]=='o' or rov[i+1]=='O') and rov[i+2].lower()==rov[i+2].lower()):
                str+=rov[i]
                i+=3
            else:
                str+=rov[i]
                i+=1

       
        return str
