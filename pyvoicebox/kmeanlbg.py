
from ._bridge import call_matlab_function

def kmeanlbg(*args, nout=1, **kwargs):
    return call_matlab_function('kmeanlbg', *args, nout=nout, **kwargs)
