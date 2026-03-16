
from ._bridge import call_matlab_function

def v_lpcrr2am(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcrr2am', *args, nout=nout, **kwargs)
