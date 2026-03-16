
from ._bridge import call_matlab_function

def psycest(*args, nout=1, **kwargs):
    return call_matlab_function('psycest', *args, nout=nout, **kwargs)
