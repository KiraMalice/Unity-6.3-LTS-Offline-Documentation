---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-isTransparent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-isTransparent.html"
source_sha256: f7744482b6fbe195123da734049d826b3b71d8f7aaadbe7df4c0e7b44044ba88
---

# [LightmapParameters](LightmapParameters.md).isTransparent

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public bool isTransparent;
```

### Description

If enabled, the object appears transparent during GlobalIllumination lighting calculations.

Backfaces are not contributing to and light travels through the surface. This is useful for emissive invisible surfaces.
