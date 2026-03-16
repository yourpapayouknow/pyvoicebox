
from ._bridge import call_matlab_function

def rhartley(*args, nout=1, **kwargs):
    return call_matlab_function('rhartley', *args, nout=nout, **kwargs)
