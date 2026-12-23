---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowDrawingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowDrawingSettings.html"
source_sha256: 9fefd6127f9fac0c2cef09d1e83ac282ec11725e3f77a0d0e62042e00e219a5c
---

# ShadowDrawingSettings

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Settings for ScriptableRenderContext.DrawShadows.

This structure describes which shadow light to render ([lightIndex](Rendering.ShadowDrawingSettings-lightIndex.md)) with what split settings ([splitData](Rendering.ShadowDrawingSettings-splitData.md)).  
  
Additional resources: [ShadowSplitData](Rendering.ShadowSplitData.md).

### Properties

| Property | Description |
| --- | --- |
| [batchLayerMask](Rendering.ShadowDrawingSettings-batchLayerMask.md) | Unity renders objects whose BatchFilterSettings.batchLayer value is enabled in this bit mask. |
| [cullingResults](Rendering.ShadowDrawingSettings-cullingResults.md) | Culling results to use. |
| [lightIndex](Rendering.ShadowDrawingSettings-lightIndex.md) | The index of the shadow-casting light to be rendered. |
| [objectsFilter](Rendering.ShadowDrawingSettings-objectsFilter.md) | Specifies the filter Unity applies to GameObjects that it renders in the shadow pass. |
| [splitIndex](Rendering.ShadowDrawingSettings-splitIndex.md) | The split index of the shadow-casting light to be rendered. With the default value of -1, Unity increments the split index from 0 for shadow renderer lists that are created consecutively for the same light index with matching filtering and masking settings. |
| [useRenderingLayerMaskTest](Rendering.ShadowDrawingSettings-useRenderingLayerMaskTest.md) | Set this to true to make Unity filter Renderers during shadow rendering. Unity filters Renderers based on the Rendering Layer Mask of the Renderer itself, and the Rendering Layer Mask of each shadow casting Light. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShadowDrawingSettings](Rendering.ShadowDrawingSettings-ctor.md) | Create a shadow settings object. |
