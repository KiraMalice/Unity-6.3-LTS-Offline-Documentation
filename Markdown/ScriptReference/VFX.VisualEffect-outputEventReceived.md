---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect-outputEventReceived.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect-outputEventReceived.html"
source_sha256: cb0d1f25b68183c0e0029f3f2d02d4f7672aaa820a423dd5ad61824d73369336
---

# [VisualEffect](VFX.VisualEffect.md).outputEventReceived

## Declaration

```csharp
public Action<VFXOutputEventArgs> outputEventReceived;
```

### Description

Output event are reported trough this callback.

If you need to store the [VFXEventAttribute](VFX.VFXEventAttribute.md) in the VisualEffect.OutputEventArgs, use the copy constructor of [VFXEventAttribute](VFX.VFXEventAttribute.md) or retrieve the value immediately. This is necessary because Unity recycles the [VFXEventAttribute](VFX.VFXEventAttribute.md).
