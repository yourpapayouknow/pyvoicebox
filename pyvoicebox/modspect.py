
from ._bridge import call_matlab_function

def modspect(*args, nout=1, **kwargs):
    return call_matlab_function('modspect', *args, nout=nout, **kwargs)
