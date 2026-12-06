# Slurm TLS

The Slurm 26.11 package uses s2n-tls 1.7.15 for daemon connections and interactive I/O. The recipe builds it with AWS-LC 5.15.0 and embeds the static cryptographic library in `libs2n.so`. Slurm’s other plugins and their dependencies continue to use the Spack OpenSSL package.

The Slurm transport requires the `cnsa_2` security policy. Enrolled endpoints use TLS 1.3, pure ML-KEM-1024 key exchange and ML-DSA-87 certificates. The `certgen/vantage` plugin generates credentials for Slurm’s callback channel. The cluster supplies the trust bundle and daemon certificates at deployment.

Both dependencies are pinned to the same source commits and SHA-256 digests as the Slurm container builds. Updating the private cryptographic library or TLS policy requires rebuilding the clients and validating a handshake with the released daemons.
