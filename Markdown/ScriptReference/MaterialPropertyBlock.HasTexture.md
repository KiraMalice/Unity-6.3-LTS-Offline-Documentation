---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasTexture.html"
source_sha256: 03225f5d2809ba129b74d1c09311337443bd35d4e933d1c146fcf49323e8eaca
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasTexture

## Declaration

```csharp
public bool HasTexture(string name);
```

## Declaration

```csharp
public bool HasTexture(int nameID);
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

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the Texture property with the given name or name ID. To set the property, use [SetTexture](MaterialPropertyBlock.SetTexture.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md), [HasVector](MaterialPropertyBlock.HasVector.md).
