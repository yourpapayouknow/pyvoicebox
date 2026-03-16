
from ._bridge import call_matlab_function

def lpcao2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcao2rf', *args, nout=nout, **kwargs)
