---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColorGamutUtility.GetColorPrimaries.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColorGamutUtility.GetColorPrimaries.html"
source_sha256: 5d017180ecec8d7905a13321a73eaea2c25c6f016dd350df5108fa834417e2a1
---

# [ColorGamutUtility](ColorGamutUtility.md).GetColorPrimaries

## Declaration

```csharp
public static ColorPrimaries GetColorPrimaries(ColorGamut gamut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gamut | The color gamut to look up. |

### Returns

**ColorPrimaries**
Color primaries for the given gamut.

### Description

Returns the color primaries mapped to the color space used by the given gamut.
