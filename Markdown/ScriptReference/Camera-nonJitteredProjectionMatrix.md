---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-nonJitteredProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-nonJitteredProjectionMatrix.html"
source_sha256: 70e30d4fe3ee3d4d3fbed351599cb5960cedf987a5ac32aa202eb5e80ed35935
---

# [Camera](Camera.md).nonJitteredProjectionMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 nonJitteredProjectionMatrix;
```

### Description

Get or set the raw projection matrix with no camera offset (no jittering).

For many temporal image effects, the camera that is currently rendering needs to be slightly offset from the default projection (that is, the camera is ‘jittered’). Use this function to specify the default (non-jittered) perspective matrix that was used before the offset was applied. It is possible to configure whether the jittered or non jittered matrix should be used for objects rendered after the opaque objects pass (transparent objects for example), see [Camera.useJitteredProjectionMatrixForTransparentRendering](Camera-useJitteredProjectionMatrixForTransparentRendering.md).  
  
If you use motion vectors and camera jittering together, use this property to keep the motion vectors stable between frames.  
  
Set the jittered matrix using [Camera.projectionMatrix](Camera-projectionMatrix.md).
