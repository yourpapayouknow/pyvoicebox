
from ._bridge import call_matlab_function

def lpcis2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcis2rf', *args, nout=nout, **kwargs)
