
from ._bridge import call_matlab_function

def v_qrdotdiv(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrdotdiv', *args, nout=nout, **kwargs)
