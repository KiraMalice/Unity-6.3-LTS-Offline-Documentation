---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StereoRenderingPath.SinglePass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StereoRenderingPath.SinglePass.html"
source_sha256: f4aa9706b70df1bd3ee62d3f06f19d2a192b4688c15816c84d84a9391690f950
---

# [StereoRenderingPath](StereoRenderingPath.md).SinglePass

## Declaration

```csharp

```

### Description

Single pass VR rendering ( via double-wide render texture ).

This is a faster rendering path for VR compared to the [StereoRenderingPath.MultiPass](StereoRenderingPath.MultiPass.md).
The speed is achieved by traversing the Scene graph only once while issuing two draw calls for each render node.  
  
The main render target has to be a double wide render target.
Scene culling & shadow map rendering is shared between the eyes.  
  
Additional resources: [PlayerSettings.stereoRenderingPath](PlayerSettings-stereoRenderingPath.md).
