
from ._bridge import call_matlab_function

def v_winenvar(*args, nout=1, **kwargs):
    return call_matlab_function('v_winenvar', *args, nout=nout, **kwargs)
