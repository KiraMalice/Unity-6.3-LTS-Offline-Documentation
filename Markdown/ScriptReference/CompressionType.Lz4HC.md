---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompressionType.Lz4HC.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompressionType.Lz4HC.html"
source_sha256: bc7bfe11bafefb2f4ce73949933eea449387a94d182095a5050facf176151d87
---

# [CompressionType](CompressionType.md).Lz4HC

## Declaration

```csharp

```

### Description

LZ4HC is a high compression variant of LZ4. LZ4HC compression results in larger compressed files than LZMA, but does not require the entire bundle to be decompressed before use.

LZ4HC compression makes it possible to load individual Assets from an Asset Bundle quickly and using less memory than LZMA compressed Asset Bundles. This compression method is not available for recompression at runtime, but LZ4 is.
