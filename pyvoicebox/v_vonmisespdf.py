
from ._bridge import call_matlab_function

def v_vonmisespdf(*args, nout=1, **kwargs):
    return call_matlab_function('v_vonmisespdf', *args, nout=nout, **kwargs)
