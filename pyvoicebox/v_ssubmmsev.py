
from ._bridge import call_matlab_function

def v_ssubmmsev(*args, nout=1, **kwargs):
    return call_matlab_function('v_ssubmmsev', *args, nout=nout, **kwargs)
