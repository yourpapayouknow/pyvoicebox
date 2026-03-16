
from ._bridge import call_matlab_function

def lpclo2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpclo2rf', *args, nout=nout, **kwargs)
