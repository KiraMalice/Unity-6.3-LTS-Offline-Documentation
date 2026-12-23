---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetGradient.html"
source_sha256: e6a6a1247eb199172823c254461fcf8d9191ae68550065f6987ba79473420502
---

# [VisualEffect](VFX.VisualEffect.md).SetGradient

## Declaration

```csharp
public void SetGradient(int nameID,
Gradient g);
```

## Declaration

```csharp
public void SetGradient(string name,
Gradient g);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| g | The new Gradient value. |

### Description

Sets the value of a named Gradient property.

Automatically changes overridden state for this property to true.
