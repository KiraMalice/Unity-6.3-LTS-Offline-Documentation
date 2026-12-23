---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetMatrix4x4.html"
source_sha256: ad70f34ae530ac35c388dff54cf3b6651d63472df7613a2c7d12e36d455993e5
---

# [VisualEffect](VFX.VisualEffect.md).SetMatrix4x4

## Declaration

```csharp
public void SetMatrix4x4(int nameID,
Matrix4x4 v);
```

## Declaration

```csharp
public void SetMatrix4x4(string name,
Matrix4x4 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Matrix4x4 value. |

### Description

Sets the value of a named Matrix4x4 property.

Automatically changes overridden state for this property to true.
