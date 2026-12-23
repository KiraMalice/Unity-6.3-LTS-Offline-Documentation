---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompressionType.Lzma.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompressionType.Lzma.html"
source_sha256: 468a2edd1fe498b3b036f94b2e03eaea62e7029dff23f5b0da53ee9855f8b39d
---

# [CompressionType](CompressionType.md).Lzma

## Declaration

```csharp

```

### Description

LZMA compression results in smaller compressed Asset Bundles but they must be entirely decompressed before use.

This means that Asset Bundles compressed with this method are smaller than they would be with LZ4 or LZ4HC, but they are slower and require more memory to load individual Assets from.
