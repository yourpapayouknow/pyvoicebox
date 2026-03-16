
from ._bridge import call_matlab_function

def v_lin2pcmu(*args, nout=1, **kwargs):
    return call_matlab_function('v_lin2pcmu', *args, nout=nout, **kwargs)
