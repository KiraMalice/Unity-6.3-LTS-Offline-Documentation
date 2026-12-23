---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FilteringSettings-forceAllMotionVectorObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FilteringSettings-forceAllMotionVectorObjects.html"
source_sha256: cd9e81945b56c6514e3092e00b41b0727977bce7c67736e65d3cabc46a95ec96
---

# [FilteringSettings](Rendering.FilteringSettings.md).forceAllMotionVectorObjects

## Declaration

```csharp
public bool forceAllMotionVectorObjects;
```

### Description

Determines if Unity renders not moving GameObjects in motion vector pass. This refers to GameObjects that have an active Motion Vector pass assigned to their Material and did not move since the last frame. This flag can be used to render both moving objects and not moving objects in the motion vector pass to populate object motion data and scene depth data together.

Additional resources: ScriptableRenderContext.DrawRenderers, [Creating a simple render loop in a custom render pipeline](../Manual/srp-creating-simple-render-loop.md).
