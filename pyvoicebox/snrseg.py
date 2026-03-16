
from ._bridge import call_matlab_function

def snrseg(*args, nout=1, **kwargs):
    return call_matlab_function('snrseg', *args, nout=nout, **kwargs)
