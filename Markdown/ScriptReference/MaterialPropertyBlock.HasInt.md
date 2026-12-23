---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.HasInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.HasInt.html"
source_sha256: 28cdaa05f3780abf748a4f1d00097d11e1adc1f44d82ed2bf6f84df4eb899fee
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).HasInt

## Declaration

```csharp
public bool HasInt(string name);
```

## Declaration

```csharp
public bool HasInt(int nameID);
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

This method is deprecated. Use [HasFloat](MaterialPropertyBlock.HasFloat.md) or [HasInteger](MaterialPropertyBlock.HasInteger.md) instead.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](MaterialPropertyBlock.HasProperty.md), [HasFloat](MaterialPropertyBlock.HasFloat.md), [HasTexture](MaterialPropertyBlock.HasTexture.md), [HasBuffer](MaterialPropertyBlock.HasBuffer.md), [HasColor](MaterialPropertyBlock.HasColor.md), [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md), [HasMatrix](MaterialPropertyBlock.HasMatrix.md), [HasVector](MaterialPropertyBlock.HasVector.md).
