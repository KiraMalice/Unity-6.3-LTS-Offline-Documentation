---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.LZ4Runtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.LZ4Runtime.html"
source_sha256: 666ce0bd436a2de3b81c5715c3e1f65ade50720dde9a85e6a34eec97acfcde7d
---

# [BuildCompression](BuildCompression.md).LZ4Runtime

## Declaration

```csharp
public static BuildCompression LZ4Runtime;
```

### Description

LZ4 Compression for runtime recompression.

LZ4 compression results in larger compressed file sizes than LZ4HC and LZMA, but does not require the entire bundle to be decompressed before use. LZ4 is a “chunk-based” algorithm, and therefore when objects are loaded from an LZ4-compressed bundle, only the corresponding chunks for that object are decompressed. This occurs on-the-fly, meaning there are no wait times for the entire bundle to be decompressed before use. The LZ4 Format was introduced in Unity 5.3 and was unavailable in prior versions.  
  
This BuildCompression is only supported for recompressing Asset Bundles at runtime and is not available for building Asset Bundles. Use LZ4 for building Asset Bundles.
