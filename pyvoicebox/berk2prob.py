
from ._bridge import call_matlab_function

def berk2prob(*args, nout=1, **kwargs):
    return call_matlab_function('berk2prob', *args, nout=nout, **kwargs)
