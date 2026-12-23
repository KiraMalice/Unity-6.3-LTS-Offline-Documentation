---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.ChunkBasedCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.ChunkBasedCompression.html"
source_sha256: 099b2765cf416f42a965aa44dc4879eab1d1e572c3da431c1e5d1134e76d7913
---

# [BuildAssetBundleOptions](BuildAssetBundleOptions.md).ChunkBasedCompression

## Declaration

```csharp

```

### Description

Use chunk-based LZ4 compression when creating the AssetBundle.

When chunk-based compression is used, the content of the AssetBundle is broken into individual segments, which are compressed independently using the [CompressionType.Lz4HC](CompressionType.Lz4HC.md) algorithm.
The resulting file is typically larger than full file [CompressionType.Lzma](CompressionType.Lzma.md) compression which is used by default,
but AssetBundles built with this format can be loaded incrementally, e.g. by only decompressing the needed chunks.
This is the default format used for AssetBundles stored in the AssetBundle Cache and provides a good balance between compression ratio and load performance.  
  
Related topics: [AssetBundles compression](../Manual/AssetBundles-Cache.md), [BuildCompression](BuildCompression.md), [CompressionType](CompressionType.md), [ArchiveHandle.Compression](Unity.IO.Archive.ArchiveHandle.Compression.md), [Caching](Caching.md), [BuildAssetBundleOptions.UncompressedAssetBundle](BuildAssetBundleOptions.UncompressedAssetBundle.md), [BuildOptions.CompressWithLz4](BuildOptions.CompressWithLz4.md).
