---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasColor.html"
source_sha256: e4407dbed44a956989a71f61ec900356c6444611a7f1a1e26b9c21be56be4479
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasColor

## Declaration

```csharp
public bool HasColor(string name);
```

## Declaration

```csharp
public bool HasColor(int nameID);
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

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the Color property with the given name or name ID. To set the property, use [SetColor](MaterialPropertyBlock.SetColor.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md), [HasVector](MaterialPropertyBlock.HasVector.md).
