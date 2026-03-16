
from ._bridge import call_matlab_function

def psycestu(*args, nout=1, **kwargs):
    return call_matlab_function('psycestu', *args, nout=nout, **kwargs)
