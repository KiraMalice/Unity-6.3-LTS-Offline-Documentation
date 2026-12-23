---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasVector.html"
source_sha256: feeced9ed72842330aced65e3344cc1019b684d58ec5e5275fc5920a69a01d9b
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasVector

## Declaration

```csharp
public bool HasVector(string name);
```

## Declaration

```csharp
public bool HasVector(int nameID);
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

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the Vector property with the given name or name ID. This also works with the Vector Array property. To set the property, use [SetVector](MaterialPropertyBlock.SetVector.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md).
