---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightShadowCasterCullingInfo-splitExclusionMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightShadowCasterCullingInfo-splitExclusionMask.html"
source_sha256: 4006f6fcdec9d8d9e550211443f9b531709a4568c1662dc97426cfb3012c80b3
---

# [LightShadowCasterCullingInfo](Rendering.LightShadowCasterCullingInfo.md).splitExclusionMask

## Declaration

```csharp
public ushort splitExclusionMask;
```

### Description

A bitmask that represents the shadow splits in [LightShadowCasterCullingInfo.splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md) Unity discards.

The bitmask is 8 bits. A bit value of 1 means Unity doesn't render the shadow split, so the CPU can end the culling job early. The least significant bit corresponds to the first shadow split, and each successive bit corresponds to the next shadow split. The maximum number of bits is the length of [LightShadowCasterCullingInfo.splitRange](Rendering.LightShadowCasterCullingInfo-splitRange.md).
