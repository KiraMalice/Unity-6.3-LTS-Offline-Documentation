---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter-occlusionMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter-occlusionMesh.html"
source_sha256: f34a6e8ef69138d112dc89d26edd4ab5eb9326f7289042049730fbc051f43bb4
---

# [XRDisplaySubsystem.XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md).occlusionMesh

## Declaration

```csharp
public Mesh occlusionMesh;
```

### Description

Represents the area in screen-space that is not visible on the XR Display.

You can use this to prevent GPU work from happening on portions of the XR textures that aren't visible in the XR display. This is an effective way to optimize the renderer.
