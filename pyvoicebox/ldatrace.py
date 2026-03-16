
from ._bridge import call_matlab_function

def ldatrace(*args, nout=1, **kwargs):
    return call_matlab_function('ldatrace', *args, nout=nout, **kwargs)
