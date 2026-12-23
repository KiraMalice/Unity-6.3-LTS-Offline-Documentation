---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasFloat.html"
source_sha256: 1296bcaac90c66c9d7b465be69f60bc476fbfdabce5f4499c4c419deb7d59c26
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasFloat

## Declaration

```csharp
public bool HasFloat(string name);
```

## Declaration

```csharp
public bool HasFloat(int nameID);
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

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the Float property with the given name or name ID. To set the property, use [SetFloat](MaterialPropertyBlock.SetFloat.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md), [HasVector](MaterialPropertyBlock.HasVector.md).
