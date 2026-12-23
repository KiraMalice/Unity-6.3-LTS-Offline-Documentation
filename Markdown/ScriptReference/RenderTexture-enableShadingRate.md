---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-enableShadingRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-enableShadingRate.html"
source_sha256: 66b4c5ef122e694ffe322f8309f23b3310fb9dd1167967078ad90e8eb5009d2e
---

# [RenderTexture](RenderTexture.md).enableShadingRate

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool enableShadingRate;
```

### Description

Make this render texture usable as a shading rate image.

When enabled, this render texture can be used as a shading rate image. This is only supported on certain platforms and graphics APIs. It's essential to note that Unity currently does not offer complete support for variable rate shading, and the associated property is reserved for future use.  
  
Additional resources: [SystemInfo.supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md).
