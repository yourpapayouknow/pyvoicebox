
from ._bridge import call_matlab_function

def v_kmeanlbg(*args, nout=1, **kwargs):
    return call_matlab_function('v_kmeanlbg', *args, nout=nout, **kwargs)
