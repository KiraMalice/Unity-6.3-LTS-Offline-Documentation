---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetVector3.html"
source_sha256: 8852d5a55d264f033aa71ee996bfb84e61932edb43c260450a41e1d55cc6faa4
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetVector3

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
The value for the Vector3 you specify. Returns `Vector3.zero` if [VFXEventAttribute.HasVector3](VFX.VFXEventAttribute.HasVector3.md) returns `false`.

### Description

Use this method to get the value of a named Vector3 property from the VFXEventAttribute.
