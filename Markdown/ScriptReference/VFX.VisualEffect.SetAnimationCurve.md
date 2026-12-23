---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetAnimationCurve.html"
source_sha256: a3fc595a3d08a63db970a0d7c040406b51b1583d10142d7735995f3b77692ea4
---

# [VisualEffect](VFX.VisualEffect.md).SetAnimationCurve

## Declaration

```csharp
public void SetAnimationCurve(int nameID,
AnimationCurve c);
```

## Declaration

```csharp
public void SetAnimationCurve(string name,
AnimationCurve c);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| c | The new Animation Curve. |
| name | The name of the property. |

### Description

Sets the value of a named Animation Curve property.

Automatically changes overridden state for this property to true.
