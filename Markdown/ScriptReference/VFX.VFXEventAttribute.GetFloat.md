---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetFloat.html"
source_sha256: 4f0b168e0239ffb90cf7d2b1c888f9df9d1301de5016bb81213abe4fc46bf098
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetFloat

## Declaration

```csharp
public float GetFloat(int nameID);
```

## Declaration

```csharp
public float GetFloat(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**float**
The value for the float you specify. Returns `0.0f` if [VFXEventAttribute.HasFloat](VFX.VFXEventAttribute.HasFloat.md) returns `false`.

### Description

Use this method to get the value of a named float property from the VFXEventAttribute.
