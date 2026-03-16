
from ._bridge import call_matlab_function

def lpcla2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcla2rf', *args, nout=nout, **kwargs)
