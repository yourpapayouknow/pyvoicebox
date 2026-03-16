
from ._bridge import call_matlab_function

def phon2sone(*args, nout=1, **kwargs):
    return call_matlab_function('phon2sone', *args, nout=nout, **kwargs)
