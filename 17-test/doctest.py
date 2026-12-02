
# module doctest permet de vérifier le fonctionnement d'exemples dans les chaînes de documentation
# Mais en general on utilise rarement 
import doctest

def my_split(str, char=' '):
    '''
    >>> my_split('je suis une chaîne', ' ')
    ['je', 'suis', 'une', 'chaîne']
    >>> my_split('je suis une chaîne')
    ['je', 'suis', 'une', 'chaîne']
    >>> my_split('je suis une chaîne', '')
    ['je suis une chaîne']
    
    '''

    res = []
    current_list = []
    for c in str:
        if(c != char):
            current_list.append(c)
        else:
            res.append(''.join(current_list))
            current_list = []
    res.append(''.join(current_list))
    return res

doctest.testmod()