"""Build hook that ships the root AGENTS.md as notecard/AGENTS.md."""

import os

from setuptools import setup
from setuptools.command.build_py import build_py


class BuildPy(build_py):
    """Copy the repository's AGENTS.md into the built notecard package."""

    def run(self):
        """Build the package, then add AGENTS.md."""
        super().run()
        if not self.dry_run:
            dest = os.path.join(self.build_lib, "notecard")
            self.mkpath(dest)
            self.copy_file("AGENTS.md", os.path.join(dest, "AGENTS.md"))


setup(cmdclass={"build_py": BuildPy})
