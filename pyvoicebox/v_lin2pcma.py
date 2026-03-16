
from ._bridge import call_matlab_function

def v_lin2pcma(*args, nout=1, **kwargs):
    return call_matlab_function('v_lin2pcma', *args, nout=nout, **kwargs)
