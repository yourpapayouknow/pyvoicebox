
from ._bridge import call_matlab_function

def lpccc2ff(*args, nout=1, **kwargs):
    return call_matlab_function('lpccc2ff', *args, nout=nout, **kwargs)
