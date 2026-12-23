---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowCastersCullingInfos-splitBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowCastersCullingInfos-splitBuffer.html"
source_sha256: 17755017756fd3465d8e9a03ee87be660430d8a60888782fac87a576d07bf3a8
---

# [ShadowCastersCullingInfos](Rendering.ShadowCastersCullingInfos.md).splitBuffer

## Declaration

```csharp
public NativeArray<ShadowSplitData> splitBuffer;
```

### Description

An array that works as a buffer to store all the [ShadowSplitData](Rendering.ShadowSplitData.md) structs you want to use for shadow casters culling.

This buffer is referred to by the [LightShadowCasterCullingInfo.splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md) of each [LightShadowCasterCullingInfo](Rendering.LightShadowCasterCullingInfo.md) in [ShadowCastersCullingInfos.perLightInfos](Rendering.ShadowCastersCullingInfos-perLightInfos.md).
