---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-shadowCustomResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-shadowCustomResolution.html"
source_sha256: bce680a3feb03369c11f2a6cc0fa9999604ae723caf6e75e955c5341a7dede81
---

# [Light](Light.md).shadowCustomResolution

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public int shadowCustomResolution;
```

### Description

The custom resolution of the shadow map.

By default, shadow map resolution is computed from its importance on screen. Setting this property to a value greater than zero will override that behavior. Please note that the shadow map resolution will still be rounded to the nearest power of two and capped by memory and hardware limits. Note that this property is supported only in the Built-in Render Pipeline. It is not supported in the High Definition Render Pipeline (HDRP) or in the Universal Render Pipeline (URP).  
  
Additional resources: [shadows](Light-shadows.md) property, [shadowResolution](Light-shadowResolution.md) property, [Shadow Mapping](../Manual/shadow-mapping.md).
