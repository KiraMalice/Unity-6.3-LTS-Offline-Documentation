---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteRendererDataAccessExtensions.GetShaderUserValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteRendererDataAccessExtensions.GetShaderUserValue.html"
source_sha256: 265ded1e483095822e197bde7c9eaa5b6a24c1d62493d132e30401cfc4b6fb75
---

# [SpriteRendererDataAccessExtensions](U2D.SpriteRendererDataAccessExtensions.md).GetShaderUserValue

## Declaration

```csharp
public static uint GetShaderUserValue(SpriteRenderer spriteRenderer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| spriteRenderer | SpriteRenderer to set the value for. |

### Returns

**uint**
The integer assigned to the renderer as a custom value.

### Description

Returns the custom value assigned to this renderer.

The `GetShaderUserValue` method returns the custom integer assigned to a renderer.  
  
**Note**: By default, the renderer’s value is 0 unless explicitly assigned.  
  
Additional resources: SpriteRenderer.SetShaderUserValue.
