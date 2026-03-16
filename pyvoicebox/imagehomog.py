
from ._bridge import call_matlab_function

def imagehomog(*args, nout=1, **kwargs):
    return call_matlab_function('imagehomog', *args, nout=nout, **kwargs)
