
from ._bridge import call_matlab_function

def v_rootstab(*args, nout=1, **kwargs):
    return call_matlab_function('v_rootstab', *args, nout=nout, **kwargs)
