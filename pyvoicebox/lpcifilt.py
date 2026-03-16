
from ._bridge import call_matlab_function

def lpcifilt(*args, nout=1, **kwargs):
    return call_matlab_function('lpcifilt', *args, nout=nout, **kwargs)
