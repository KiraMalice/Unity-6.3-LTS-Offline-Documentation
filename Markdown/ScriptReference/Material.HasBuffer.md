---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasBuffer.html"
source_sha256: 7e6da37eeaa0f8f74e0a56f5c41bf1cfe0f7ce173bd9cfe15ea3ca700a5c70ab
---

# [Material](Material.md).HasBuffer

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasBuffer(string name);
```

## Declaration

```csharp
public bool HasBuffer(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |

### Returns

**bool**
Returns true if the ShaderLab file assigned to the Material has this property.

### Description

Checks if the ShaderLab file assigned to the Material has a ComputeBuffer property with the given name.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
