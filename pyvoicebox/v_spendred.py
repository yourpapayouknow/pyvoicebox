
from ._bridge import call_matlab_function

def v_spendred(*args, nout=1, **kwargs):
    return call_matlab_function('v_spendred', *args, nout=nout, **kwargs)
