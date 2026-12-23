---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowSplitData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowSplitData.html"
source_sha256: 7b2dc23a37e9ba9ab20d8f4a487fac82ad3e0f1dc70e48e3dae17b05e1783984
---

# ShadowSplitData

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes the culling information for a given shadow split (e.g. directional cascade).

### Static Properties

| Property | Description |
| --- | --- |
| [maximumCullingPlaneCount](Rendering.ShadowSplitData-maximumCullingPlaneCount.md) | The maximum number of culling planes. |

### Properties

| Property | Description |
| --- | --- |
| [cullingMatrix](Rendering.ShadowSplitData-cullingMatrix.md) | The model view projection matrix Unity uses to cull objects it renders into this shadow map. |
| [cullingNearPlane](Rendering.ShadowSplitData-cullingNearPlane.md) | The near plane distance that Unity uses to cull objects. Unity transforms the objects with ShadowSplitData.cullingMatrix, and then culls the ones that are farther than the near plane distance. |
| [cullingPlaneCount](Rendering.ShadowSplitData-cullingPlaneCount.md) | The number of culling planes. |
| [cullingSphere](Rendering.ShadowSplitData-cullingSphere.md) | The culling sphere. The first three components of the vector describe the sphere center, and the last component specifies the radius. |
| [shadowCascadeBlendCullingFactor](Rendering.ShadowSplitData-shadowCascadeBlendCullingFactor.md) | A multiplier applied to the radius of the culling sphere.Values must be in the range 0 to 1. With higher values, Unity culls more objects. Lower makes the cascades share more rendered objects. Using lower values allows blending between different cascades as they then share objects. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCullingPlane](Rendering.ShadowSplitData.GetCullingPlane.md) | Gets a culling plane. |
| [SetCullingPlane](Rendering.ShadowSplitData.SetCullingPlane.md) | Sets a culling plane. |
