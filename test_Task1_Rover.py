'''
    Student shall write their names here
        1. Johan Omara
       
'''

import unittest
from Task1_Rover import rovar

class test_string(unittest.TestCase):
    '''
        _LOWER_CONSTANTS = "bcdfghjklmnpqrstvwxz" #missing some letters
        _UPPER_CONSTANTS = "BCdFGHJKLMNPQRSTVWXZ"   #missing some letters
        Swedish vowels = ['a', 'e', 'i', 'o', 'u', 'y', 'å', 'ä', 'ö']

        Write your TCs based on the lab instructions. One TC has been written below as an example
        
    '''
    _LOWER_CONSTANTS = "bcdfghjklmnpqrstvwxz"
    _UPPER_CONSTANTS = "BCDFGHJKLMNPQRSTVWXZ"
    _SWE_VOWELS_LOWER= ['a', 'e', 'i', 'o', 'u', 'y', 'å', 'ä', 'ö']
    _SWE_VOWELS_UPPER= ['A', 'E', 'I', 'O', 'U', 'Y', 'Å', 'Ä', 'Ö']
    _NUMBERS=['1','2','3','4','5','6','7','8','9','0']
    _SPECIAL_CHARS = ['!','”', '#', '€','%','&','/','(',')',',','.', '-','_', '@','$']

    def setUp(self):
        '''
            Set up shared resources = Class instance to access rover class methods
        '''
        self.rv = rovar()

    
    #=====start null input
    #test enrove null input None
    def test_enrove_null_input(self):
        Variable= None
        self.assertIsNone(self.rv.enrove(Variable),"Variable should be None")

    #test derove null input None
    def test_derove_null_input(self):
        Variable= None
        self.assertIsNone(self.rv.derove(Variable),"Variable should be None")
    #=====end null input


    #=====start empty string
    # Test enrove empty input
    def test_empty_input_enrove(self):
        self.assertEqual(self.rv.enrove(''),'')

    # Test derove empty input
    def test_empty_input_derove(self):
        self.assertEqual(self.rv.derove(''),'')
    #===== end epmty string


    #=====start non emptystring tests
    # test case to check all lower case enrove
    def test_enrove_all_lower(self):
       for i in self._LOWER_CONSTANTS:
           env=i+'o'+i
           self.assertEqual(self.rv.enrove(i), env)
    

    
    '''
    #Test fail when mixing upper and lower
    # test case to check all lower case derove
    def test_derove_all_lower(self):
       for i in self._LOWER_CONSTANTS:
           env=i+'O'+i
           self.assertEqual(self.rv.derove(env), i)
    '''
    #Test fail because enrove expect capital letter O it should expect both
    # test case to check mix upper and lower case derove
    def test_derove_mix_lower_upper_case(self):
       for i in self._LOWER_CONSTANTS:
           env=i+'O'+i.upper()
           self.assertEqual(self.rv.derove(env), i)

    # test case to check all lower case derove
    def test_derove_all_lower(self):
       for i in self._LOWER_CONSTANTS:
           env=i+'o'+i
           self.assertEqual(self.rv.derove(env), i)

    # test case to check all upper case enrove
    def test_enrove_all_upper(self):
        for i in self._UPPER_CONSTANTS:
            env=i+'o'+i
            self.assertEqual(self.rv.enrove(i),env)


    #Test fail here because o is small letter env=i+'o'+i, only work if env=i+'O'+i
    # the provided site does not care if o is upper or lower
    #  
    # test case to check all upper case derove
    def test_derove_all_upper(self):
       for i in self._UPPER_CONSTANTS:
           env=i+'o'+i  
           self.assertEqual(self.rv.derove(env), i)
    


    # test case to check all swedish lower case vowels enrove
    def test_enrove_all_vowels_lower(self):
        for i in self._SWE_VOWELS_LOWER:
            self.assertEqual(self.rv.enrove(i), i)

    # test case to check all swedish lower case vowels derove
    def test_derove_all_vowels_lower(self):
        for i in self._SWE_VOWELS_LOWER:
            self.assertEqual(self.rv.derove(i), i)

    # test case to check all swedish upper case vowels enrove
    def test_enrove_all_vowels_upper(self):
        for i in self._SWE_VOWELS_UPPER:
            self.assertEqual(self.rv.enrove(i), i)

    # test case to check all swedish upper case vowels derove
    def test_derove_all_vowels_upper(self):
        for i in self._SWE_VOWELS_UPPER:
            self.assertEqual(self.rv.derove(i), i)


    # test case to handle all numbers enrove
    def test_enrove_all_numbers(self):
        for i in self._NUMBERS:
            self.assertEqual(self.rv.enrove(i),i)
    
    # test case to handle all numbers derove
    def test_derove_all_numbers(self):
        for i in self._NUMBERS:
            self.assertEqual(self.rv.derove(i),i)


    # test case to handle special characters enrove
    def test_enrove_all_special_chars(self):
        for i in self._SPECIAL_CHARS:
            self.assertEqual(self.rv.enrove(i),i)

    # test case to handle special chars derove
    def test_derove_all_special_chars(self):
        for i in self._SPECIAL_CHARS:
            self.assertEqual(self.rv.derove(i),i)

if __name__ == '__main__': # pragma: no cover
    print("***********START OF All TEST CASES RESULTS SHOWN BELOW**************")
    unittest.main(verbosity = 2)


    #python -m pytest --cov
    #python -m pytest --cov --cov-report=term-missing
    #python -m pytest --cov --cov-report=html
    #python -m pytest --cov --cov-branch --cov-report=term-missing
    