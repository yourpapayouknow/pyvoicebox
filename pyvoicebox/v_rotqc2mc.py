
from ._bridge import call_matlab_function

def v_rotqc2mc(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotqc2mc', *args, nout=nout, **kwargs)
