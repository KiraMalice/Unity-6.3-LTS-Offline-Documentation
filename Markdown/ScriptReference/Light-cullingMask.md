---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-cullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-cullingMask.html"
source_sha256: ab486390b8d1e7b698e89e82978de921dd1f1539352f051f05c863d1089142bf
---

# [Light](Light.md).cullingMask

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public int cullingMask;
```

### Description

This is used to light certain objects in the Scene selectively.

A [GameObject](GameObject.md) will only be illuminated by a light if that light's `cullingMask/`
includes the layer chosen for the GameObject (ie, the mask bit for the layer must be set to 1
for the object to receive any light).
See [Layers](../Manual/Layers.md) for more information about layer masking.
Additional resources: [Light component](../Manual/class-Light.md).
