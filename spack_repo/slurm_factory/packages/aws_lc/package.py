# Copyright (c) 2025 Vantage Compute Corporation. and contributors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage


class AwsLc(CMakePackage):
    """Private static cryptography for Slurm s2n and callback credentials."""

    homepage = "https://github.com/aws/aws-lc"
    url = "https://codeload.github.com/aws/aws-lc/tar.gz/4378134b6206a0a0fa62f31367d0729ca0780e4c"
    version(
        "5.15.0",
        sha256="0dc828957382a8a1b3dc3782e7c553e65663a61ef23427298d0bd94a9983f511",
        url=url,
        extension="tar.gz",
    )
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.10:", type="build")
    depends_on("perl", type="build")

    def cmake_args(self):
        return [
            self.define("BUILD_SHARED_LIBS", False),
            self.define("BUILD_TESTING", False),
            self.define("BUILD_TOOL", False),
            self.define("DISABLE_GO", True),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
            self.define("CMAKE_INSTALL_LIBDIR", "lib"),
        ]
