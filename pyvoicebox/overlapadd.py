
from ._bridge import call_matlab_function

def overlapadd(*args, nout=1, **kwargs):
    return call_matlab_function('overlapadd', *args, nout=nout, **kwargs)
