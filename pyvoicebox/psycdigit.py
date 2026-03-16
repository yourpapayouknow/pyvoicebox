
from ._bridge import call_matlab_function

def psycdigit(*args, nout=1, **kwargs):
    return call_matlab_function('psycdigit', *args, nout=nout, **kwargs)
