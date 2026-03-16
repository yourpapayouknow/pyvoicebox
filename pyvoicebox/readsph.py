
from ._bridge import call_matlab_function

def readsph(*args, nout=1, **kwargs):
    return call_matlab_function('readsph', *args, nout=nout, **kwargs)
