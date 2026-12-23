---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchFilterSettings-sceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchFilterSettings-sceneCullingMask.html"
source_sha256: 15ae11ccfc55366b6fa3117a4ad2d45e1705e236f2eddb1495e60f11507d0458
---

# [BatchFilterSettings](Rendering.BatchFilterSettings.md).sceneCullingMask

## Declaration

```csharp
public ulong sceneCullingMask;
```

### Description

Use this bit mask to discard the draw commands in a particular context. A draw command is not discarded if the expression `(1 << layer) & sceneCullingMask` is true. This field is typically used when rendering Editor previews.
