---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetAnimationCurve.html"
source_sha256: 4a5e0152f9254c13ce5db68069bdd6532f2ddfd1ee23aa8da8ff766f521c5242
---

# [VisualEffect](VFX.VisualEffect.md).GetAnimationCurve

## Declaration

```csharp
public AnimationCurve GetAnimationCurve(int nameID);
```

## Declaration

```csharp
public AnimationCurve GetAnimationCurve(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**AnimationCurve**
The value for the Animation Curve you specify. Returns an empty Animation Curve if [VisualEffect.HasAnimationCurve](VFX.VisualEffect.HasAnimationCurve.md) returns `false`.

### Description

Gets the value of a named Animation Curve property.
