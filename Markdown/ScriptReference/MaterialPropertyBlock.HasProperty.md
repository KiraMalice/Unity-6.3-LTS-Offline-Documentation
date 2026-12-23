---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasProperty.html"
source_sha256: dd6eb877d5375ee950dac62c312e2c4373268a20da1b72f899bab34333623fec
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasProperty

## Declaration

```csharp
public bool HasProperty(string name);
```

## Declaration

```csharp
public bool HasProperty(int nameID);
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

Checks if [MaterialPropertyBlock](MaterialPropertyBlock.md) has the property with the given name or name ID. To set the property, use one of the Set methods for [MaterialPropertyBlock](MaterialPropertyBlock.md).

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasInt](MaterialPropertyBlock.HasInt.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md), [HasVector](MaterialPropertyBlock.HasVector.md).
