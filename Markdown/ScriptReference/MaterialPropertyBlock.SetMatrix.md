---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetMatrix.html"
source_sha256: 730d643d5d6f3803127249c1f03f550da6a06a3eb58cce6e95f67cf8ff6ae1c8
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetMatrix

## Declaration

```csharp
public void SetMatrix(string name,
Matrix4x4 value);
```

## Declaration

```csharp
public void SetMatrix(int nameID,
Matrix4x4 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The matrix value to set. |

### Description

Set a matrix property.

Adds a property to the block. If a matrix property with the given name already exists, the old value is replaced.  
  
Additional resources: [SetColor](MaterialPropertyBlock.SetColor.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetTexture](MaterialPropertyBlock.SetTexture.md).
