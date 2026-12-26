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


class S2nTls(CMakePackage):
    """Slurm TLS with its own statically linked AWS-LC."""

    homepage = "https://github.com/aws/s2n-tls"
    url = "https://codeload.github.com/aws/s2n-tls/tar.gz/64cc836e9ad9c5178582c964e35b608c478e0501"
    license("Apache-2.0")
    version(
        "1.7.17",
        sha256="de26b3f0b04390ac22c96bbcc7e46e8b11ad81a5f5c1b0cacc33fa35d2e033a6",
        url=url,
        extension="tar.gz",
    )
    depends_on("c", type="build")
    depends_on("cmake@3.10:", type="build")
    depends_on("slurm_factory.aws-lc@=5.19.0", type="build")

    def cmake_args(self):
        aws_lc = self.spec["aws-lc"].prefix
        return [
            self.define("crypto_ROOT", aws_lc),
            self.define("crypto_STATIC_LIBRARY", join_path(aws_lc.lib, "libcrypto.a")),
            self.define("crypto_INCLUDE_DIR", aws_lc.include),
            self.define("CMAKE_PREFIX_PATH", aws_lc),
            self.define("CMAKE_INSTALL_LIBDIR", "lib"),
            self.define("S2N_INTERN_LIBCRYPTO", True),
            self.define("BUILD_SHARED_LIBS", True),
            self.define("BUILD_TESTING", False),
        ]
