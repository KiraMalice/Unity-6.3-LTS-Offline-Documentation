---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetVector4.html"
source_sha256: dd2cf0195dc68c01b86856e47dc9a5bd4f49c93e2bd4321c3b467a7e4de5eeba
---

# [VisualEffect](VFX.VisualEffect.md).SetVector4

## Declaration

```csharp
public void SetVector4(int nameID,
Vector4 v);
```

## Declaration

```csharp
public void SetVector4(string name,
Vector4 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector4 value. |

### Description

Sets the value of a named Vector4 or Color property.

Automatically changes overridden state for this property to true.
