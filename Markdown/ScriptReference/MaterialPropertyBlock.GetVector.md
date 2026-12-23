---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetVector.html"
source_sha256: 78e59917a42d80780d8685008c9e92e1fbbe9b3def4ed72132a74af32cf626b8
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetVector

## Declaration

```csharp
public Vector4 GetVector(string name);
```

## Declaration

```csharp
public Vector4 GetVector(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a vector from the property block.

Returns zero vector if not found. If the value is previously set using [SetColor](MaterialPropertyBlock.SetColor.md), the returned vector value is the sRGB color value converted for the active color space.  
  
Additional resources: [GetColor](MaterialPropertyBlock.GetColor.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetColor](MaterialPropertyBlock.SetColor.md).
