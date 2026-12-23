---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetMesh.html"
source_sha256: 723e5a7a78b8d986ba6bfd03cc0403ef01213bc961b55e91d33c8a0be385507b
---

# [VisualEffect](VFX.VisualEffect.md).SetMesh

## Declaration

```csharp
public void SetMesh(int nameID,
Mesh m);
```

## Declaration

```csharp
public void SetMesh(string name,
Mesh m);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| m | The new Mesh value. |

### Description

Sets the value of a named Mesh property.

Automatically changes overridden state for this property to true.
