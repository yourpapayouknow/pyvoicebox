
from ._bridge import call_matlab_function

def v_voicebox_update(*args, nout=1, **kwargs):
    return call_matlab_function('v_voicebox_update', *args, nout=nout, **kwargs)
