
from ._bridge import call_matlab_function

def sigalign(*args, nout=1, **kwargs):
    return call_matlab_function('sigalign', *args, nout=nout, **kwargs)
