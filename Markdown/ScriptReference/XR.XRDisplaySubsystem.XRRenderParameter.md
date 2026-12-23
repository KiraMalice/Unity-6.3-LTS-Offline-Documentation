---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter.html"
source_sha256: 6ea8fb962ffd670909cbefdd6634afdc99b4dd7da49627446a44147f2312a9bc
---

# XRRenderParameter

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

A single viewpoint that must be rendered by the render pipeline. Contains a target viewport and texture array slice within a corresponding [renderTarget](XR.XRDisplaySubsystem.XRRenderPass-renderTarget.md).

### Properties

| Property | Description |
| --- | --- |
| [isPreviousViewValid](XR.XRDisplaySubsystem.XRRenderParameter-isPreviousViewValid.md) | Determines whether XRDisplaySubsystem.XRRenderParameter.previousView is valid for use in a frame. |
| [occlusionMesh](XR.XRDisplaySubsystem.XRRenderParameter-occlusionMesh.md) | Represents the area in screen-space that is not visible on the XR Display. |
| [previousView](XR.XRDisplaySubsystem.XRRenderParameter-previousView.md) | Previous frame view matrix for use in motion vector calculation. Use XRDisplaySubsystem.XRRenderParameter.isPreviousViewValid to determine if previous view is valid for use. When late latching is enabled, previous view is also adjusted for late latching. |
| [projection](XR.XRDisplaySubsystem.XRRenderParameter-projection.md) | The projection matrix that the render pipeline should use to render to the renderTarget. |
| [textureArraySlice](XR.XRDisplaySubsystem.XRRenderParameter-textureArraySlice.md) | The slice of the output texture array that the render pipeline should render to. |
| [view](XR.XRDisplaySubsystem.XRRenderParameter-view.md) | World transform that the render pipeline should use to render to the renderTarget. |
| [viewport](XR.XRDisplaySubsystem.XRRenderParameter-viewport.md) | Selects the viewport of the output texture renderTarget. |
| [visibleMesh](XR.XRDisplaySubsystem.XRRenderParameter-visibleMesh.md) | Represents the area in screen-space that is visible on the XR Display. |
