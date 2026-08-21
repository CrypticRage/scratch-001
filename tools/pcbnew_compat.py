"""Import the distro pcbnew bindings, venv or not.

The SWIG bindings live in /usr/lib/python3/dist-packages (shipped by the `kicad`
package, version-matched to kicad-cli). A venv created without
--system-site-packages hides that directory from `import`, which turns every
board-reading tool into `ModuleNotFoundError: No module named 'pcbnew'` -- while
`kicad-cli` keeps working, because shell PATH is not sys.path. That combination
reads as "but pcbnew is right there", so this shim retries with the distro path
appended and, if the compiled .so still will not load (a venv built on a
different interpreter than the system 3.x the .so was compiled against), says
exactly that instead of leaving a bare traceback.
"""
import os
import sys

DIST_PACKAGES = '/usr/lib/python3/dist-packages'


def import_pcbnew():
    """Return the pcbnew module, swallowing the C++ import-time assert noise.

    The C++ side prints a PROPERTY_ENUM assert to fd 2 on import. It is harmless
    and unfixable from here, but it lands in every caller's stderr, so swallow it
    at the file-descriptor level -- Python-level redirection cannot see a C++ write.
    """
    devnull = os.open(os.devnull, os.O_WRONLY)
    saved = os.dup(2)
    os.dup2(devnull, 2)
    try:
        try:
            import pcbnew
        except ModuleNotFoundError:
            sys.path.append(DIST_PACKAGES)
            try:
                import pcbnew
            except ImportError as e:
                raise SystemExit(
                    f'pcbnew bindings not importable: {e}\n'
                    f'  They are {DIST_PACKAGES}/pcbnew.py (distro package `kicad`),'
                    f' hidden from a venv created without --system-site-packages.\n'
                    f'  This interpreter: {sys.executable}'
                    f' (Python {sys.version.split()[0]}).'
                    f' If appending the path did not help, the venv is built on a'
                    f' different interpreter than the compiled _pcbnew.so --'
                    f' run the tool with /usr/bin/python3 instead.')
        return pcbnew
    finally:
        os.dup2(saved, 2)
        os.close(saved)
        os.close(devnull)
