---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetFloat.html"
source_sha256: 93fb2a1b3dafdfa23f53ed6af77c57dadd1194b384c019af11bb84c9b322a1c2
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetFloat

## Declaration

```csharp
public void SetFloat(int nameID,
float f);
```

## Declaration

```csharp
public void SetFloat(string name,
float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| f | The new float value. |

### Description

Use this method to set the value of a float with the name you pass in.
