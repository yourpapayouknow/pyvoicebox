
from ._bridge import call_matlab_function

def melcepst(*args, nout=1, **kwargs):
    return call_matlab_function('melcepst', *args, nout=nout, **kwargs)
