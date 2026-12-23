---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetFloat.html"
source_sha256: 66b1c7f96720805adecdbe5d2c1b3ca304ab1fcfe428439bc81174bf78b1663f
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetFloat

## Declaration

```csharp
public void SetFloat(string name,
float value);
```

## Declaration

```csharp
public void SetFloat(int nameID,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The float value to set. |

### Description

Set a float property.

Adds a property to the block. If a float property with the given name already exists, the old value is replaced.  
  
Additional resources: [SetColor](MaterialPropertyBlock.SetColor.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md), [SetTexture](MaterialPropertyBlock.SetTexture.md).
