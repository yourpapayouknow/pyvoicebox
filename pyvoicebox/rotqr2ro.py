
from ._bridge import call_matlab_function

def rotqr2ro(*args, nout=1, **kwargs):
    return call_matlab_function('rotqr2ro', *args, nout=nout, **kwargs)
