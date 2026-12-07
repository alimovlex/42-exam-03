#!/usr/bin/env python3

import subprocess
import os
import pathlib

# Running a multi-line Bash script
bash_script = """
#!/bin/bash
echo "This is running inside Python!"
for i in {1..3}; do
    echo "Count $i"
done
"""

script_name = "run.sh"
shell_name = "bash "

pathlib.Path(script_name).write_text(bash_script)
os.system(shell_name + script_name)
subprocess.run([shell_name + script_name], shell=True)
subprocess.call([shell_name + script_name], shell=True)
