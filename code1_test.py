from code1 import total
import pytest

# sans pytest
#def test_total () :
#    a = total([1, 2 ,3]) == 6
#    b = total([1, -1]) == 0
#    c = total([-1, -1]) == -2
#    d = total([1]) == 1
#    e = total([]) == 0
#    return (a, b, c, d, e)
#
#print(test_total())

# avec pytest
def test_total():
    #Les use cases :
    """La somme de plusieurs éléments d'une liste doit être correcte"""
    assert(total([1.0, 2.0, 3.0])) == 5.0

    """1 - 1 = 0"""
    assert total([1,-1]) == 0

    """-1 -1 = -2"""
    assert total([-1,-1]) == -2

    #Les edge cases :
    """La somme doit être égal à l'unique élément"""
    assert(total([1.0])) == 1.0

    """La somme d'une liste vide doit être 0"""
    assert total([]) == 0

def test_total_raises_exception_on_non_list_arguments():
    with pytest.raises(TypeError):
         total(1)


