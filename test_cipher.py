'''
    Student shall write their names here
        1. Johan Omara
        
'''

import unittest
from cipher import cipher


class test_cipher(unittest.TestCase):

  
    def setUp(self):
        self.ciph= cipher()

    #non empty string tests
    # Test palindrome
    def test_palindrome(self):
        self.assertEqual(self.ciph.sw_cipher('anna'),'anna')

    # Test repeated letter
    def test_repeated_letter(self):
        self.assertEqual(self.ciph.sw_cipher('annas'),'sanna')
    
    # Test unique letter
    def test_unique_letter (self):
        self.assertEqual(self.ciph.sw_cipher('cat'),'atc')
    
    # Test rule priority
    def test_rule_priority(self):
        self.assertEqual(self.ciph.sw_cipher('noon'),'noon')

    # Test string with digits
    def test_numbers(self):
        str='bans1a'
        self.assertEqual(self.ciph.sw_cipher(str),'bans1a')

    # Test string with special case
    def test_cpecial_case(self):
        str='bannana!'
        self.assertEqual(self.ciph.sw_cipher(str),str)


    # Test mixed case palindrome
    def test_mixed_case_palindrome_and_rule(self):
        str='Anna'
        self.assertEqual(self.ciph.sw_cipher(str),'Anna')


    # Test mixed case repeated letter
    def test_mixed_case_repeated_letter(self):
        str='Pythonn'
        self.assertEqual(self.ciph.sw_cipher(str),'nnohtyP')
    
    # Test mixed case unique
    def test_mixed_case_unique(self):
        str='Python'
        self.assertEqual(self.ciph.sw_cipher(str),'ythonP')
    #==== end of non-empty string tests 


    # Test empty string
    def test_empty(self):

        self.assertEqual(self.ciph.sw_cipher(''),'')
    
    # Test None string
    def test_none(self):
        str=None
        self.assertIsNone(self.ciph.sw_cipher(str),'str should be None')


    def test_one_letter(self):
        str='a'
        self.assertEqual(self.ciph.sw_cipher(str),str)


    def test_two_letters(self):
        str ='ab'
        self.assertEqual(self.ciph.sw_cipher(str),'ba')

if __name__=='__main__': ## pragma: no cover
    print("***********START OF All TEST CASES RESULTS SHOWN BELOW**************")
    unittest.main(verbosity = 2)

# py -m pytest test_cipher.py --cov=cipher --cov=test_cipher --cov-branch --cov-report=html