
from ._bridge import call_matlab_function

def v_phon2sone(*args, nout=1, **kwargs):
    return call_matlab_function('v_phon2sone', *args, nout=nout, **kwargs)
