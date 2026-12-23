---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildCompression.UncompressedRuntime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildCompression.UncompressedRuntime.html"
source_sha256: b3648be1425d2822bc61cbe4cac6b1fd05df950dcb08476984bc53bca0690a45
---

# [BuildCompression](BuildCompression.md).UncompressedRuntime

## Declaration

```csharp
public static BuildCompression UncompressedRuntime;
```

### Description

Uncompressed Asset Bundle.

Uncompressed Asset Bundles are large, but are the fastest to access once downloaded. Uncompressed bundles are 16-byte aligned.  
  
This BuildCompression is only supported for recompressing Asset Bundles at runtime and is not available for building Asset Bundles. Use Uncompressed for building Asset Bundles.
