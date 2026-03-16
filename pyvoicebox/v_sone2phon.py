
from ._bridge import call_matlab_function

def v_sone2phon(*args, nout=1, **kwargs):
    return call_matlab_function('v_sone2phon', *args, nout=nout, **kwargs)
