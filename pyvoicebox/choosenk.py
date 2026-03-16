
from ._bridge import call_matlab_function

def choosenk(*args, nout=1, **kwargs):
    return call_matlab_function('choosenk', *args, nout=nout, **kwargs)
