---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.VRWindowsMixedReality-depthBufferSharingEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.VRWindowsMixedReality-depthBufferSharingEnabled.html"
source_sha256: c0f22bb34a5f8668c0492e8c16f21dc7dc44aa9ed9789934601cf9ccc9cf0794
---

**Removed**

# [PlayerSettings.VRWindowsMixedReality](PlayerSettings.VRWindowsMixedReality.md).depthBufferSharingEnabled

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool depthBufferSharingEnabled;
```

### Description

Toggle support for sharing the depth buffer between Unity and the OS. This allows for stability improvements when running in Windows Mixed Reality. For immersive headsets this allows the operating system to reproject the rendered scene when there is a loss of accuracy in tracking. For Holographic headsets this allows for the operating system to automatically set a focus point along the plane that intersects the most content in your scene.  
  
 Additional resources: [WMR input and interaction concepts](../Manual/wmr_input_types.md)
