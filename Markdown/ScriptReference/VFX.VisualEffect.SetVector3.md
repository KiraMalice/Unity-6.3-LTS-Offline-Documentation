---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetVector3.html"
source_sha256: c59bdbb1e2617c069fc8ea2cee865071f426b1cdcddaaa5b9196dda2ab5b1262
---

# [VisualEffect](VFX.VisualEffect.md).SetVector3

## Declaration

```csharp
public void SetVector3(int nameID,
Vector3 v);
```

## Declaration

```csharp
public void SetVector3(string name,
Vector3 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector3 value. |

### Description

Sets the value of a named Vector3 property.

Automatically changes overridden state for this property to true.
