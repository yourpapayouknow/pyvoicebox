
from ._bridge import call_matlab_function

def rotqr2mr(*args, nout=1, **kwargs):
    return call_matlab_function('rotqr2mr', *args, nout=nout, **kwargs)
