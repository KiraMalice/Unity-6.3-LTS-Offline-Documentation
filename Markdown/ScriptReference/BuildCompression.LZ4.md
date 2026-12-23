---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.LZ4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.LZ4.html"
source_sha256: 25534c7ff61f37c8797d0b01c31e5e12db6be6396f79be971cacbf527ff70d20
---

# [BuildCompression](BuildCompression.md).LZ4

## Declaration

```csharp
public static BuildCompression LZ4;
```

### Description

LZ4HC "Chunk Based" Compression.

LZ4HC (LZ4 High Compression) compression results in smaller compressed file sizes than LZ4 and larger compressed file sizes than LZMA, but does not require the entire bundle to be decompressed before use like LZMA. LZ4(HC) is a “chunk-based” algorithm, and therefore when objects are loaded from an LZ4(HC)-compressed bundle, only the corresponding chunks for that object are decompressed. This occurs on-the-fly, meaning there are no wait times for the entire bundle to be decompressed before use. The LZ4 Format was introduced in Unity 5.3 and was unavailable in prior versions.  
  
This BuildCompression is only supported for building Asset Bundles and is not available for recompression at runtime. Use LZ4Runtime for runtime recompression.
