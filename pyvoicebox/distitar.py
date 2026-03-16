
from ._bridge import call_matlab_function

def distitar(*args, nout=1, **kwargs):
    return call_matlab_function('distitar', *args, nout=nout, **kwargs)
