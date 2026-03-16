
from ._bridge import call_matlab_function

def frq2cent(*args, nout=1, **kwargs):
    return call_matlab_function('frq2cent', *args, nout=nout, **kwargs)
