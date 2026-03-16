
from ._bridge import call_matlab_function

def v_voicebox(*args, nout=1, **kwargs):
    return call_matlab_function('v_voicebox', *args, nout=nout, **kwargs)
