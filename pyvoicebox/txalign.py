
from ._bridge import call_matlab_function

def txalign(*args, nout=1, **kwargs):
    return call_matlab_function('txalign', *args, nout=nout, **kwargs)
