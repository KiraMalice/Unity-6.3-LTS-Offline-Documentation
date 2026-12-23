---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetFloat.html"
source_sha256: 3db8e44bae8e153c704b3891f2c79c318413eb16be5617cef826f82d27a32be6
---

# [VisualEffect](VFX.VisualEffect.md).GetFloat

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
The value for the float you specify. Returns `0.0f` if [VisualEffect.HasFloat](VFX.VisualEffect.HasFloat.md) returns `false`.

### Description

Gets the value of a named float property.
