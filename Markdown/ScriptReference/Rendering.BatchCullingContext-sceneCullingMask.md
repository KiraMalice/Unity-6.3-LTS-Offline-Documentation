---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-sceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-sceneCullingMask.html"
source_sha256: acb2069d41f4ca2e79f24a0b2c5044a13b7a37b7ed4ab5edc63b0321d4f091e0
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).sceneCullingMask

## Declaration

```csharp
public ulong sceneCullingMask;
```

### Description

Use this bit mask to discard the draw commands in a particular context. A draw command is not discarded if the expression `(1 << layer) & sceneCullingMask` is true. This field is typically used when rendering Editor previews.
