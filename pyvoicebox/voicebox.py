
from ._bridge import call_matlab_function

def voicebox(*args, nout=1, **kwargs):
    return call_matlab_function('voicebox', *args, nout=nout, **kwargs)
