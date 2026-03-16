
from ._bridge import call_matlab_function

def usasi(*args, nout=1, **kwargs):
    return call_matlab_function('usasi', *args, nout=nout, **kwargs)
