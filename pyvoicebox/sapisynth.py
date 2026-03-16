
from ._bridge import call_matlab_function

def sapisynth(*args, nout=1, **kwargs):
    return call_matlab_function('sapisynth', *args, nout=nout, **kwargs)
