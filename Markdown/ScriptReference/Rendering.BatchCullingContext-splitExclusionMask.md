---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-splitExclusionMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-splitExclusionMask.html"
source_sha256: ff028c267fe443cb3750a307bd61cdeb68f45ea9120402ce429a0860e38fa119
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).splitExclusionMask

## Declaration

```csharp
public ushort splitExclusionMask;
```

### Description

A bitmask that represents the [BatchCullingContext.cullingSplits](Rendering.BatchCullingContext-cullingSplits.md) Unity ignores in a [BatchDrawCommand](Rendering.BatchDrawCommand.md) struct.

The bitmask is 8 bits. A bit value of 1 means Unity ignores the culling split. The least significant bit corresponds to the first culling split in the [BatchCullingContext.cullingSplits](Rendering.BatchCullingContext-cullingSplits.md) array, and each successive bit corresponds to the next culling split, up to a maximum of six bits. This means that any of the bits set to 1 in the exclusion mask do not need to be set in the BatchDrawCommand.splitMask either.
