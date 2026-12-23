---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SRPBatcher-Enable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher-Enable.html"
source_sha256: a0de82c9356feb98b367da76fe8d6b3dd06883786cfa0ab877691ae4e36b533e
---

# Enable the SRP Batcher in URP

To activate the SRP Batcher in URP:

1. In the Project window, select the [URP asset](urp/universalrp-asset.md).
2. In the Inspector for the URP asset, in the **Rendering** section, enable **SRP Batcher**. If this option is not visible, configure Unity to [display advanced properties in a URP asset](urp/urp-asset-additional-settings.md).

> **Note**: If assets or shaders in a project are not optimized for use with the SRP Batcher, low performance devices might be more performant when you disable the SRP Batcher.
