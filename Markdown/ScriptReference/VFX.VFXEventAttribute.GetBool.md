---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetBool.html"
source_sha256: b8753d5b7076497e39921359183862a969329e7d3fa5bf95ef0a141506ea4b16
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetBool

## Declaration

```csharp
public bool GetBool(int nameID);
```

## Declaration

```csharp
public bool GetBool(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**bool**
The value for the bool you specify. Returns `false` if [VFXEventAttribute.HasBool](VFX.VFXEventAttribute.HasBool.md) returns `false`.

### Description

Use this method to get the value of a named bool property from the VFXEventAttribute.
