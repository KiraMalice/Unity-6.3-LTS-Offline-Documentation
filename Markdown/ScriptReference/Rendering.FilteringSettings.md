---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FilteringSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FilteringSettings.html"
source_sha256: e0861c6db94f861d18fa6a0e5535058f82f314233dad7b53e78d5fb43751a771
---

# FilteringSettings

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A struct that represents filtering settings for ScriptableRenderContext.DrawRenderers.

A `FilteringSettings` struct describes how to filter the set of objects that ScriptableRenderContext.DrawRenderers receives, so that Unity draws a subset of them.  
  
Additional resources: ScriptableRenderContext.DrawRenderers, [Creating a simple render loop in a custom render pipeline](../Manual/srp-creating-simple-render-loop.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultValue](Rendering.FilteringSettings-defaultValue.md) | Creates a FilteringSettings struct that contains default values for all properties. With these default values, Unity does not perform any filtering. |

### Properties

| Property | Description |
| --- | --- |
| [batchLayerMask](Rendering.FilteringSettings-batchLayerMask.md) | Represents which BatchRendererGroup batch layers to enable for rendering. |
| [excludeMotionVectorObjects](Rendering.FilteringSettings-excludeMotionVectorObjects.md) | Determines if Unity excludes GameObjects that are in motion from rendering. This refers to GameObjects that have an active Motion Vector pass assigned to their Material or have set the Motion Vector mode to per object motion (Menu: Mesh Renderer > Additional Settings > Motion Vectors > Per Object Motion). For Unity to exclude a GameObject from rendering, the GameObject must have moved since the last frame. To exclude a GameObject manually, enable a Motion Vector pass. |
| [forceAllMotionVectorObjects](Rendering.FilteringSettings-forceAllMotionVectorObjects.md) | Determines if Unity renders not moving GameObjects in motion vector pass. This refers to GameObjects that have an active Motion Vector pass assigned to their Material and did not move since the last frame. This flag can be used to render both moving objects and not moving objects in the motion vector pass to populate object motion data and scene depth data together. |
| [layerMask](Rendering.FilteringSettings-layerMask.md) | Unity renders objects whose GameObject.layer value is enabled in this bit mask. |
| [renderingLayerMask](Rendering.FilteringSettings-renderingLayerMask.md) | Unity renders objects whose Renderer.renderingLayerMask value is enabled in this bit mask. |
| [renderQueueRange](Rendering.FilteringSettings-renderQueueRange.md) | Unity renders objects whose Material.renderQueue value is within range specified by this RenderQueueRange. |
| [sortingLayerRange](Rendering.FilteringSettings-sortingLayerRange.md) | Unity renders objects whose SortingLayer.value value is within range specified by this SortingLayerRange. |

### Constructors

| Constructor | Description |
| --- | --- |
| [FilteringSettings](Rendering.FilteringSettings-ctor.md) | Creates a FilteringSettings struct for use with Rendering.ScriptableRenderContext.DrawRenderers. |
