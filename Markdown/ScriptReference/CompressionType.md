---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompressionType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompressionType.html"
source_sha256: 3e21b393666dbd888feb70a33b0d74c8b0389da86b2e7a8416d02e9d6a5e7c58
---

# CompressionType

enumeration

## Declaration

```csharp

```

### Description

Compression Method for Asset Bundles.

When building or recompressing Asset Bundles, these are the available compression methods. Some of these are only available for building and cannot be used for recompression.  
  
 Additional resources: [AssetBundles compression](../Manual/AssetBundles-Cache.md), [AssetBundle.RecompressAssetBundleAsync](AssetBundle.RecompressAssetBundleAsync.md), [ArchiveHandle.Compression](Unity.IO.Archive.ArchiveHandle.Compression.md).

### Properties

| Property | Description |
| --- | --- |
| [None](CompressionType.None.md) | Uncompressed Asset Bundles are larger than compressed Asset Bundles, but they are the fastest to access once downloaded. |
| [Lzma](CompressionType.Lzma.md) | LZMA compression results in smaller compressed Asset Bundles but they must be entirely decompressed before use. |
| [Lz4](CompressionType.Lz4.md) | LZ4 compression results in larger compressed files than LZMA, but does not require the entire bundle to be decompressed before use. |
| [Lz4HC](CompressionType.Lz4HC.md) | LZ4HC is a high compression variant of LZ4. LZ4HC compression results in larger compressed files than LZMA, but does not require the entire bundle to be decompressed before use. |
