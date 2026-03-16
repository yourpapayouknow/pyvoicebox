
from ._bridge import call_matlab_function

def v_teager(*args, nout=1, **kwargs):
    return call_matlab_function('v_teager', *args, nout=nout, **kwargs)
