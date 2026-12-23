---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetVector3.html"
source_sha256: 466a774473e274e4c120077d6129ff491f311024df5d52f3f6bda951dd8cc78d
---

# [VisualEffect](VFX.VisualEffect.md).GetVector3

## Declaration

```csharp
public Vector3 GetVector3(int nameID);
```

## Declaration

```csharp
public Vector3 GetVector3(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Vector3**
The value for the Vector3 you specify. Returns `Vector3.zero` if [VisualEffect.HasVector3](VFX.VisualEffect.HasVector3.md) returns `false`.

### Description

Gets the value of a named Vector3 property.
