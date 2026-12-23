---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetMatrix4x4.html"
source_sha256: 475573cb9df3cb6ed8c98e7f6ef5e13b959cb78d75e501a05699f4b893671189
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetMatrix4x4

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(int nameID);
```

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Matrix4x4**
The value for the Matrix4x4 you specify. Returns `Matrix4x4.identity` if [VFXEventAttribute.HasMatrix4x4](VFX.VFXEventAttribute.HasMatrix4x4.md) returns `false`.

### Description

Use this method to get the value of a named Matrix4x4 property from the VFXEventAttribute.
