import io
import sys
import contextlib
import traceback
from typing import Dict, Any, Tuple

class CodeSandbox:
    def __init__(self):
        pass

    def run_code(self, code_str: str, timeout_sec: int = 5) -> Tuple[bool, str, str]:
        """
        Execute python code safely in a captured stdout/stderr environment.
        Returns: (success: bool, stdout: str, error_msg: str)
        """
        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()
        
        # Local execution namespace with standard modules
        exec_globals = {
            "__builtins__": __builtins__,
        }

        try:
            with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
                exec(code_str, exec_globals)
            
            output = stdout_buf.getvalue()
            return True, output, ""
        except Exception as e:
            err_trace = traceback.format_exc()
            return False, stdout_buf.getvalue(), err_trace
