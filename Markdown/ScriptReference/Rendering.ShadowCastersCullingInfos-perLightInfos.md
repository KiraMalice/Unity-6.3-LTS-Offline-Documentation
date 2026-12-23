---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowCastersCullingInfos-perLightInfos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowCastersCullingInfos-perLightInfos.html"
source_sha256: b5b2bf257114c967126784a873b86aa06ecc650c3c5a70bfbe621ba73e40711d
---

# [ShadowCastersCullingInfos](Rendering.ShadowCastersCullingInfos.md).perLightInfos

## Declaration

```csharp
public NativeArray<LightShadowCasterCullingInfo> perLightInfos;
```

### Description

An array of [LightShadowCasterCullingInfo](Rendering.LightShadowCasterCullingInfo.md).

Each entry in this array is associated with the [VisibleLight](Rendering.VisibleLight.md) at the same position in the array [CullingResults.visibleLights](Rendering.CullingResults-visibleLights.md). Therefore, both arrays must have the same size. The [LightShadowCasterCullingInfo.splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md) of each entry describes a range in the array [ShadowCastersCullingInfos.splitBuffer](Rendering.ShadowCastersCullingInfos-splitBuffer.md). An entry with [LightShadowCasterCullingInfo.splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md) set to (0,0) will cause shadow casters culling and shadow maps rendering to be skipped for this light.
