---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetVector4.html"
source_sha256: 98ffee4b578f1ba0112fd104112780935ed43a9d3ab5d63e0d54b5b263942b3b
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetVector4

## Declaration

```csharp
public void SetVector4(int nameID,
Vector4 v);
```

## Declaration

```csharp
public void SetVector4(string name,
Vector4 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector4 value. |

### Description

Use this method to set the value of a Vector4 with the name you pass in.
