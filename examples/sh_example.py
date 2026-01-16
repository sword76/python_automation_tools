# NOTE: The 'sh' library might require specific system utilities to be installed.
# For example, 'git' needs to be available in your system's PATH.
# Install with: pip install sh

import sh

# Example: List files in /usr/bin
print(sh.ls("-l", "/usr/bin"))

# Example: Grep for 'python' in /etc (might require root permissions or specific files)
# This might not work as expected or produce errors depending on your system and permissions.
# print(sh.grep(sh.ls("/etc"), "python"))

# Example: Git commands - uncomment and adapt to your git repository if needed
# sh.git.checkout("master")
# sh.git.pull()