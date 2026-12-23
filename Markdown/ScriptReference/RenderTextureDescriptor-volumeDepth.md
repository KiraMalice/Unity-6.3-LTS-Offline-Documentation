---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-volumeDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-volumeDepth.html"
source_sha256: 2b83e28778381a0d684363fbce3c2153a49d8916c24506bc70b2ea7367aa7dda
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).volumeDepth

## Declaration

```csharp
public int volumeDepth;
```

### Description

Volume extent of a 3D render texture.

For volumetric render textures (see [dimension](RenderTextureDescriptor-dimension.md)), this variable determines the volume extent.
Ignored for non-3D textures. The valid range for 3D textures is 1 to 2000.
