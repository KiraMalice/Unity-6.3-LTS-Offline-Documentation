---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetColor.html"
source_sha256: b803da5f85d6466c8039741c2044033945b2d09b956ab1ad53ec1718f5ccacf2
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetColor

## Declaration

```csharp
public Color GetColor(string name);
```

## Declaration

```csharp
public Color GetColor(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a color from the property block.

Returns (0, 0, 0, 0) if not found. If the value is previously set using [SetColor](MaterialPropertyBlock.SetColor.md), the returned value is converted from the currently active color space back to the sRGB color space.  
  
Additional resources: [GetVector](MaterialPropertyBlock.GetVector.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetColor](MaterialPropertyBlock.SetColor.md).
