---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetAnimationCurve.html"
source_sha256: 182d5eb280158535df90a4339750e76cfa5387258884eb97d56e03c6d2bd7d77
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetAnimationCurve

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
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a an animation curve that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
