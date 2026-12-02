# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage


class Llhttp(CMakePackage):
    """
    Fast HTTP message parser based on llparse.

    llhttp is the maintained successor of http-parser. Slurm 26.11 and later
    prefer it for slurmrestd and the other HTTP endpoints, and need llhttp 9
    or newer. The recipe is carried here because the Spack package set that
    Slurm Factory pins (releases/v2025.07) does not ship one.
    """

    homepage = "https://llhttp.org/"
    url = "https://github.com/nodejs/llhttp/archive/refs/tags/release/v9.4.4.tar.gz"
    git = "https://github.com/nodejs/llhttp.git"

    license("MIT")

    version("9.4.4", sha256="5600adb1498f82a9c719b8eb19310021737388e0d92362a6d47be532710d3c96")

    variant("shared", default=True, description="Build shared library")
    variant("static", default=True, description="Build static library")

    depends_on("c", type="build")
    # project() names no languages, so CMake also checks for a C++ compiler
    depends_on("cxx", type="build")
    depends_on("cmake@3.25:", type="build")

    conflicts("~shared~static", msg="llhttp requires at least one library variant")

    def cmake_args(self):
        return [
            self.define_from_variant("LLHTTP_BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("LLHTTP_BUILD_STATIC_LIBS", "static"),
        ]
