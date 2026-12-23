---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerState-loopIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerState-loopIndex.html"
source_sha256: cb793f501188b97fdc917749088ae83f38f5ff10f3e7df85397846daff6f2619
---

# [VFXSpawnerState](VFX.VFXSpawnerState.md).loopIndex

## Declaration

```csharp
public int loopIndex;
```

### Description

The current index of loop.

This value should be less than [VFXSpawnerState.loopCount](VFX.VFXSpawnerState-loopCount.md). Unity compares this value to [VFXSpawnerState.loopCount](VFX.VFXSpawnerState-loopCount.md) at the current iteration to decide on the next state.
