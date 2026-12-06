#!/usr/bin/env python3
"""Print the Homebrew formula for a release.

    python3 scripts/homebrew/formula.py 1.0.0 <sha256 of the tag's tarball>

The release workflow runs this and pushes the result to
thomaschaplin/homebrew-tap as Formula/asciifireplace.rb.
"""

import re
import sys

FORMULA = '''\
class Asciifireplace < Formula
  include Language::Python::Shebang

  desc "Crackling ASCII fireplace for your terminal"
  homepage "https://github.com/thomaschaplin/asciifireplace"
  url "https://github.com/thomaschaplin/asciifireplace/archive/refs/tags/v{version}.tar.gz"
  sha256 "{sha256}"
  license "GPL-2.0-or-later"

  depends_on "python@3.15"

  def install
    rewrite_shebang detected_python_shebang, "asciifireplace"
    bin.install "asciifireplace"
  end

  test do
    assert_equal "asciifireplace #{{version}}", shell_output("#{{bin}}/asciifireplace --version").strip
    assert_match "[___", shell_output("#{{bin}}/asciifireplace --snapshot")
  end
end
'''


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: formula.py <version> <sha256>")
    version, sha256 = sys.argv[1], sys.argv[2]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit("version should look like 1.2.3, not %r" % version)
    if not re.fullmatch(r"[0-9a-f]{64}", sha256):
        sys.exit("sha256 should be 64 hex digits, not %r" % sha256)
    sys.stdout.write(FORMULA.format(version=version, sha256=sha256))


if __name__ == "__main__":
    main()
