---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.LZMA.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.LZMA.html"
source_sha256: 3089e3ae68a70f373a96701e2e58c30c6fd624566dc8e518ba50e82e5d58ad36
---

# [BuildCompression](BuildCompression.md).LZMA

## Declaration

```csharp
public static BuildCompression LZMA;
```

### Description

LZMA Compression.

LZMA-Compressed bundles give the smallest possible download size, but have relatively slow decompression resulting in higher apparent load times and greater memory use at runtime.  
  
This BuildCompression is only supported for building Asset Bundles and is not available for recompression at runtime.
