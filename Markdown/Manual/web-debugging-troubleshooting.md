---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/web-debugging-troubleshooting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/web-debugging-troubleshooting.html"
source_sha256: 2ba971559fb866e75d9c88c27f0bc7c7995436aa568108fcd448ec79218aa6c5
---

# Troubleshoot common Web build errors

Resolve common Web build problems such as memory exhaustion, server configuration issues, and unsupported compression formats.

## Problem: The build runs out of memory

This is a common problem, especially on 32-bit browsers. For more information on Web memory issues and how to fix them, refer to the documentation on [Memory in Unity Web](webgl-memory.md).

## Error message: Incorrect header check

The browser console log usually prints this error due to incorrect server configuration. For more information on how to deploy a release build, refer to documentation on [Deploying compressed builds](webgl-deploying.md).

## Error message: Decompressing this format (1) isn’t supported on this platform

The browser console log prints this error when the content tries to load an AssetBundle compressed using LZMA, which Unity Web doesn’t support. Re-compress the AssetBundle using LZ4 compression to solve this problem. For more information on compression for Web, refer to documentation on [Web building](webgl-building.md), particularly the **AssetBundles** section.

## Additional resources

- [Debug and troubleshoot Web builds](webgl-debugging.md)
- [Debug Web builds in development](web-debugging-development.md)
- [Debug production Web builds](web-debugging-production.md)
