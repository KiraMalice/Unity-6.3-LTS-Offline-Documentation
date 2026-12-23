---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-cullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-cullingMask.html"
source_sha256: 1ba6dae2f346d377fa28cbd2ca97811706ed732206aefed50b101b1608c57252
---

# [Camera](Camera.md).cullingMask

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public int cullingMask;
```

### Description

This is used to render parts of the Scene selectively.

For example if a [GameObject](GameObject.md)'s `layer` is set to 2, and the second bit of the camera's `cullingMask` is set to zero, the GameObject will be invisible to the camera. See [Layers](../Manual/Layers.md) for more information.  
  
Additional resources: [camera component](../Manual/class-Camera.md).
