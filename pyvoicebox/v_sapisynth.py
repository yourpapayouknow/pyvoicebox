
from ._bridge import call_matlab_function

def v_sapisynth(*args, nout=1, **kwargs):
    return call_matlab_function('v_sapisynth', *args, nout=nout, **kwargs)
