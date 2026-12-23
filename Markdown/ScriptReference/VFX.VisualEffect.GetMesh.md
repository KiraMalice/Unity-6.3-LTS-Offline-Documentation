---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetMesh.html"
source_sha256: ce8ad7097dc273268efc8db5a2778877ddc84ab685cfcb84131798dcb8af4057
---

# [VisualEffect](VFX.VisualEffect.md).GetMesh

## Declaration

```csharp
public Mesh GetMesh(int nameID);
```

## Declaration

```csharp
public Mesh GetMesh(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Mesh**
The value for the Mesh you specify. Returns `null` if [VisualEffect.HasMesh](VFX.VisualEffect.HasMesh.md) returns `false`.

### Description

Gets the value of a named Mesh property.
