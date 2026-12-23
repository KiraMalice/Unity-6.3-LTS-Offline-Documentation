---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetInt.html"
source_sha256: 72e57265c6de4510770330db09309ff153258a8d3dbd4d8e7e2569c200167a5b
---

# [VisualEffect](VFX.VisualEffect.md).GetInt

## Declaration

```csharp
public int GetInt(int nameID);
```

## Declaration

```csharp
public int GetInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**int**
The value for the integer you specify. Returns `0` if [VisualEffect.HasInt](VFX.VisualEffect.HasInt.md) returns `false`.

### Description

Get a named exposed integer.
