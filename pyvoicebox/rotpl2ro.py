
from ._bridge import call_matlab_function

def rotpl2ro(*args, nout=1, **kwargs):
    return call_matlab_function('rotpl2ro', *args, nout=nout, **kwargs)
