---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-farClipPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-farClipPlane.html"
source_sha256: f521116ee3aa261f60a4d927e5a1e36dd2efd3ba955f2f86374f012324ba194d
---

# [Camera](Camera.md).farClipPlane

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float farClipPlane;
```

### Description

The distance of the far clipping plane from the Camera, in world units.

The far clipping plane is furthest point of the Camera's view frustum. The Camera cannot see geometry that is further this distance. For more information, see [Understanding the view frustum](../Manual/UnderstandingFrustum.md).  
  
In the Unity Editor, this corresponds to the **Clipping Planes: Far** property in the Camera component Inspector.  
  
Additional resources: [Camera Inspector reference](../Manual/class-Camera.md), [Camera.nearClipPlane](Camera-nearClipPlane.md), [layerCullDistances](Camera-layerCullDistances.md).
