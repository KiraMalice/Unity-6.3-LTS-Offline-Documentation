---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetVector4.html"
source_sha256: b635cd7343c69896b7d64d0125e23433a5c063fbb313621862952fa61e13d711
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetVector4

## Declaration

```csharp
public Vector4 GetVector4(int nameID);
```

## Declaration

```csharp
public Vector4 GetVector4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Vector4**
The value for the Vector4 you specify. Returns `Vector4.zero` if [VFXEventAttribute.HasVector4](VFX.VFXEventAttribute.HasVector4.md) returns `false`.

### Description

Use this method to get the value of a named Vector4 property from the VFXEventAttribute.
