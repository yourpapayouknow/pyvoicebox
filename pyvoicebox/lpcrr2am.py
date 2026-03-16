
from ._bridge import call_matlab_function

def lpcrr2am(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrr2am', *args, nout=nout, **kwargs)
