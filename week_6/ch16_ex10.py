"""
S       F(S)
''       ''
’a’     ’a’
’ab’    ’ba’
’abc’   ’cba’
’abcd’  ’dcba’
--------------------------------------------
F(S) = S[-1] + F(S[:-1])
"""
def F(s):
    """return the reverse of a string"""
    # base case
    if len(s) == 0:
        return ''
    # elif len(s) == 1:   # this can be handled in the recursive case
    #     return s[0]
    else: # recursive case, put the last char at the front and reverse the remaining string
        return s[-1] + F(s[0:-1])

print(F('a'))