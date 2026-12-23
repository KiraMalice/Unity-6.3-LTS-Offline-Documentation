---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.html"
source_sha256: f994a33caaf6fddc9837b7e3c16f399d2143c7042253b5496f6427c2d9b2e0cd
---

# BuildCompression

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains information about compression methods, compression levels and block sizes that are supported by Asset Bundle compression at build time and recompression at runtime.

The formats that are currently supported are exposed with static properties. There are three supported BuildCompression types for compressing AssetBundles during builds (LZ4, LZMA and Uncompressed) and two supported recompression methods for runtime (LZ4Runtime and UncompressedRuntime).  
  
 Additional resources: [AssetBundle.RecompressAssetBundleAsync](AssetBundle.RecompressAssetBundleAsync.md), [AssetBundles compression](../Manual/AssetBundles-Cache.md), [BuildAssetBundleOptions.ChunkBasedCompression](BuildAssetBundleOptions.ChunkBasedCompression.md), [BuildAssetBundleOptions.UncompressedAssetBundle](BuildAssetBundleOptions.UncompressedAssetBundle.md), [BuildOptions.CompressWithLz4](BuildOptions.CompressWithLz4.md), [CompressionType](CompressionType.md), [Caching](Caching.md).

### Static Properties

| Property | Description |
| --- | --- |
| [LZ4](BuildCompression.LZ4.md) | LZ4HC "Chunk Based" Compression. |
| [LZ4Runtime](BuildCompression.LZ4Runtime.md) | LZ4 Compression for runtime recompression. |
| [LZMA](BuildCompression.LZMA.md) | LZMA Compression. |
| [Uncompressed](BuildCompression.Uncompressed.md) | Uncompressed Asset Bundle. |
| [UncompressedRuntime](BuildCompression.UncompressedRuntime.md) | Uncompressed Asset Bundle. |
