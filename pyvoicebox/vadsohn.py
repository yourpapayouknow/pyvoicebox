
from ._bridge import call_matlab_function

def vadsohn(*args, nout=1, **kwargs):
    return call_matlab_function('vadsohn', *args, nout=nout, **kwargs)
