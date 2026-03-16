
from ._bridge import call_matlab_function

def rotqr2ax(*args, nout=1, **kwargs):
    return call_matlab_function('rotqr2ax', *args, nout=nout, **kwargs)
