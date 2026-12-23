---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetBool.html"
source_sha256: 397dd8be472623a31241596329ba13d6fb04e8d5d48d38d0ff629958259953b7
---

# [VisualEffect](VFX.VisualEffect.md).GetBool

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
The value for the bool you specify. Returns `false` if [VisualEffect.HasBool](VFX.VisualEffect.HasBool.md) returns `false`.

### Description

Gets the value of a named bool property.
