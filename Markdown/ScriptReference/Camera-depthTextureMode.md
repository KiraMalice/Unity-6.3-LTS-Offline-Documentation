---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-depthTextureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-depthTextureMode.html"
source_sha256: 7712318b54c527f5bf6cf5deb52f62b06a93c916777289346b6e7b0bd0051faa
---

# [Camera](Camera.md).depthTextureMode

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public DepthTextureMode depthTextureMode;
```

### Description

How and if camera generates a depth texture.

A camera can build a screen-space depth texture. This is mostly useful for image post-processing
effects. Note that generating the texture incurs a performance cost.  
  
Additional resources: [Using camera's depth textures](../Manual/SL-CameraDepthTexture.md), [DepthTextureMode](DepthTextureMode.md).
