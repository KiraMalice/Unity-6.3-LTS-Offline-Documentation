---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-activeTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-activeTexture.html"
source_sha256: f03c6ee42be0b44bf158c5eaa6c2ed412d36a8f16d83fd2d07c6dcc1c4f7a2c3
---

# [Camera](Camera.md).activeTexture

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public RenderTexture activeTexture;
```

### Description

Gets the temporary RenderTexture target for this Camera.

The current Camera being rendered applies its image to this temporary render target. The render target is accessible in the Camera's OnPostRender method.  
  
Additional resources: [Camera.OnPostRender](Camera.OnPostRender.md)
