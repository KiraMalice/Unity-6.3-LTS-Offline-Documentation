---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetInt.html"
source_sha256: c7e3f5fe29266c7ac76a64874faceef9d4c925f3576ce53428b60c5730d9c6d7
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetInt

## Declaration

```csharp
public int GetInt(int nameID);
```

## Declaration

```csharp
public int GetInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**int**
The value for the integer you specify. Returns `0` if [VFXEventAttribute.HasInt](VFX.VFXEventAttribute.HasInt.md) returns `false`.

### Description

Use this method to get the value of a named integer property from the VFXEventAttribute.
