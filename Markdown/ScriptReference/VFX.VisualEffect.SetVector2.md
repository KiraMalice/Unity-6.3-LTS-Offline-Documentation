---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetVector2.html"
source_sha256: 95643c9f2492d0ac5bf2f80d03c27820a158767f46b32fe709898a945f2a99e0
---

# [VisualEffect](VFX.VisualEffect.md).SetVector2

## Declaration

```csharp
public void SetVector2(int nameID,
Vector2 v);
```

## Declaration

```csharp
public void SetVector2(string name,
Vector2 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector2 value. |

### Description

Sets the value of a named Vector2 property.

Automatically changes overridden state for this property to true.
