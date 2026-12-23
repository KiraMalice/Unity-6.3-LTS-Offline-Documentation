---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-nearClipPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-nearClipPlane.html"
source_sha256: 09a86fcb31a2393d7c250865b5778663000ed2186af075f41b28aa197d2fb6da
---

# [Camera](Camera.md).nearClipPlane

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float nearClipPlane;
```

### Description

The distance of the near clipping plane from the Camera, in world units.

The near clipping plane is nearest point of the Camera's view frustum. The Camera cannot see geometry that is closer than this distance. For more information, see [Understanding the view frustum](../Manual/UnderstandingFrustum.md).  
  
 In the Unity Editor, this corresponds to the **Clipping Planes: Near** property in the Camera component Inspector.  
  
Additional resources: [Camera Inspector reference](../Manual/class-Camera.md), [Camera.farClipPlane](Camera-farClipPlane.md), [layerCullDistances](Camera-layerCullDistances.md).
