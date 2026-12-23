---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasMatrix.html"
source_sha256: 210e67c5e06754663efcd53a910ecdd2e865954da0728417b7701d5864fec8b6
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasMatrix

## Declaration

```csharp
public bool HasMatrix(string name);
```

## Declaration

```csharp
public bool HasMatrix(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |

### Returns

**bool**
Returns true if [MaterialPropertyBlock](MaterialPropertyBlock.md) has this property.

### Description

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the Matrix property with the given name or name ID. This also works with the Matrix Array property. To set the property, use [SetMatrix](MaterialPropertyBlock.SetMatrix.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasVector](MaterialPropertyBlock.HasVector.md).
