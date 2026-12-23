---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightShadowCasterCullingInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightShadowCasterCullingInfo.html"
source_sha256: 5bac44afd0a5fb6eb9a82a360317173f88477740654b371057db0f6744e5accf
---

# LightShadowCasterCullingInfo

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This structure contains the information to perform shadow caster culling for a given light.

Additional resources: [ShadowCastersCullingInfos](Rendering.ShadowCastersCullingInfos.md).

### Properties

| Property | Description |
| --- | --- |
| [projectionType](Rendering.LightShadowCasterCullingInfo-projectionType.md) | The projection type of the shadow-casting light to be rendered. For example, directional light shadow-maps will have orthographic projection. Spot lights will usually have perspective projection, but you might want to implement orthographically-projected box-shaped spot lights in your scriptable renderer pipeline. |
| [splitExclusionMask](Rendering.LightShadowCasterCullingInfo-splitExclusionMask.md) | A bitmask that represents the shadow splits in LightShadowCasterCullingInfo.splitRange Unity discards. |
| [splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md) | The range of ShadowSplitData to use for this light. |
