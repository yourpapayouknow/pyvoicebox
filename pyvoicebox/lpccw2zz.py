
from ._bridge import call_matlab_function

def lpccw2zz(*args, nout=1, **kwargs):
    return call_matlab_function('lpccw2zz', *args, nout=nout, **kwargs)
