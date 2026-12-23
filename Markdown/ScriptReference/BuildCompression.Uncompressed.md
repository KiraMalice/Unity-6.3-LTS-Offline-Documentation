---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.Uncompressed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.Uncompressed.html"
source_sha256: d8632994c708069745dd0f135f4d9716541ea125cecbe343506040a71af2f2d1
---

# [BuildCompression](BuildCompression.md).Uncompressed

## Declaration

```csharp
public static BuildCompression Uncompressed;
```

### Description

Uncompressed Asset Bundle.

Uncompressed Asset Bundles are large, but are the fastest to access once downloaded. Uncompressed bundles are 16-byte aligned.  
  
This BuildCompression is only supported for building Asset Bundles and is not available for recompression at runtime. Use UncompressedRuntime for recompression.
