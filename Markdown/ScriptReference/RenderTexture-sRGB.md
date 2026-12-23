---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-sRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-sRGB.html"
source_sha256: 53e131c1dfe785ddb6ecca14f080be983b9e88e43d97d3513e584300aec59437
---

# [RenderTexture](RenderTexture.md).sRGB

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool sRGB;
```

### Description

Does this render texture use sRGB read/write conversions? (Read Only).

When [Linear color space](../Manual/LinearLighting.md) is used, render textures can perform Linear to sRGB conversions when rendering into them and sRGB to Linear conversions when sampling them in the shaders.  
  
The value of this property is based on the "readWrite" parameter of the [RenderTexture](RenderTexture.md) constructor.  
  
Additional resources: [RenderTextureReadWrite](RenderTextureReadWrite.md) for more details.
