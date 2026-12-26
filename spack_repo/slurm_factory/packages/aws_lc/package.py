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
    url = "https://codeload.github.com/aws/aws-lc/tar.gz/99ba05918ab9a80159d7404f8aefc2c21fb668ed"
    version(
        "5.19.0",
        sha256="7580d3eae309b7215d3b73ac91f305c18bb87d82d854ed5b0846ad8e757b3e6e",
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
