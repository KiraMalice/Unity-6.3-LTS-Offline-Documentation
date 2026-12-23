---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FilteringSettings-excludeMotionVectorObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FilteringSettings-excludeMotionVectorObjects.html"
source_sha256: fb9f19bea18de0b13c56a104bf87b8359a92d3dadd4f8d0a67de252662fbb7c7
---

# [FilteringSettings](Rendering.FilteringSettings.md).excludeMotionVectorObjects

## Declaration

```csharp
public bool excludeMotionVectorObjects;
```

### Description

Determines if Unity excludes GameObjects that are in motion from rendering. This refers to GameObjects that have an active Motion Vector pass assigned to their Material or have set the Motion Vector mode to **per object motion** (Menu: **Mesh Renderer > Additional Settings > Motion Vectors > Per Object Motion**).
For Unity to exclude a GameObject from rendering, the GameObject must have moved since the last frame. To exclude a GameObject manually, enable a [Motion Vector](../Manual/class-MeshRenderer.md) pass.

Additional resources: ScriptableRenderContext.DrawRenderers, [Creating a simple render loop in a custom render pipeline](../Manual/srp-creating-simple-render-loop.md).
