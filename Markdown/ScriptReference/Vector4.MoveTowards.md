---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.MoveTowards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.MoveTowards.html"
source_sha256: 53462765da641d0f1131f485e57cdc4403c9b578f7273cce215732ba454ffeb4
---

# [Vector4](Vector4.md).MoveTowards

## Declaration

```csharp
public static Vector4 MoveTowards(Vector4 current,
Vector4 target,
float maxDistanceDelta);
```

### Parameters

| Parameter | Description |
| --- | --- |
| current | The current point. |
| target | The target point. |
| maxDistanceDelta | The maximum distance to allow. Use a negative value to push the vector away from the `target`. |

### Returns

**Vector4**
The new position, moved from `current` towards `target` by at most `maxDistanceDelta`.

### Description

Moves a point `current` towards `target`.

This is essentially the same as [Vector4.Lerp](Vector4.Lerp.md) but instead the method ensures that the distance moved never exceeds `maxDistanceDelta`.
Negative values of `maxDistanceDelta` pushes the vector away from `target`.
