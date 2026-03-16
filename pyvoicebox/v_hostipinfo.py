
from ._bridge import call_matlab_function

def v_hostipinfo(*args, nout=1, **kwargs):
    return call_matlab_function('v_hostipinfo', *args, nout=nout, **kwargs)
