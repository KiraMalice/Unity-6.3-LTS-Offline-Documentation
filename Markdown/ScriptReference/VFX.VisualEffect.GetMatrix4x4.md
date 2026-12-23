---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetMatrix4x4.html"
source_sha256: d7b082fa1bf3b19e831d4926cb627722bbff8c5666aaed4148beb80b77b0a737
---

# [VisualEffect](VFX.VisualEffect.md).GetMatrix4x4

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(int nameID);
```

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Matrix4x4**
The value for the Matrix4x4 you specify. Returns `Matrix4x4.identity` if [VisualEffect.HasMatrix4x4](VFX.VisualEffect.HasMatrix4x4.md) returns `false`.

### Description

Gets the value of a named Matrix4x4 property.
