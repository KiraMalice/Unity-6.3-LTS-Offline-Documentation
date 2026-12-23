---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StereoRenderingPath.Instancing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StereoRenderingPath.Instancing.html"
source_sha256: 0f51a9fb6a27894a34046a08cc855171e07605fe43dccb5926a1fdf6d9aa66e7
---

# [StereoRenderingPath](StereoRenderingPath.md).Instancing

## Declaration

```csharp

```

### Description

Single pass VR rendering ( via instanced rendering ).

This is an optimization over the [StereoRenderingPath.SinglePass](StereoRenderingPath.SinglePass.md) method.
The Scene graph is traversed only once and there will be only one instanced draw call issued for each render node thus reducing the bandwidth required to render the Scene.  
  
This method is compatible with the regular instanced.
Special hardware support is required for this to run.
The main render target has to be an array render target.
Scene culling & shadow map rendering is shared between the eyes.  
  
Additional resources: [PlayerSettings.stereoRenderingPath](PlayerSettings-stereoRenderingPath.md).
