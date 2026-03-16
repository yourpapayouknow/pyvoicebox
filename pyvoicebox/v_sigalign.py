
from ._bridge import call_matlab_function

def v_sigalign(*args, nout=1, **kwargs):
    return call_matlab_function('v_sigalign', *args, nout=nout, **kwargs)
