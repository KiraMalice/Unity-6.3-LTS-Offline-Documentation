---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetVector.html"
source_sha256: 668dda421fdcc4d55c7a714e9cf1b2c8e21c2ad02ebd0604352cad016f09b436
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetVector

## Declaration

```csharp
public void SetVector(string name,
Vector4 value);
```

## Declaration

```csharp
public void SetVector(int nameID,
Vector4 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The [Vector4](Vector4.md) value to set. |

### Description

Set a vector property.

Adds a property to the block. If a vector property with the given name already exists, the old value is replaced. If the property is previously added using [SetColor](MaterialPropertyBlock.SetColor.md), the value is automatically converted to active color space as if ::SetColor is called.  
  
Additional resources: [SetColor](MaterialPropertyBlock.SetColor.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md), [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetTexture](MaterialPropertyBlock.SetTexture.md).
