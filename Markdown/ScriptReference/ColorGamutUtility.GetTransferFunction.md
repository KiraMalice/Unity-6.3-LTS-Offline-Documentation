---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColorGamutUtility.GetTransferFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColorGamutUtility.GetTransferFunction.html"
source_sha256: 66029d23448eec3ad4cb4d61dc6ab91e60745d3f0884b73afdbe668d4370ed8f
---

# [ColorGamutUtility](ColorGamutUtility.md).GetTransferFunction

## Declaration

```csharp
public static TransferFunction GetTransferFunction(ColorGamut gamut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gamut | The color gamut to look up. |

### Returns

**TransferFunction**
The transfer function that the given gamut uses.

### Description

Returns the transfer function that the given gamut uses on the current platform.

Due to platform differences, the encoding of a specific ColorGamut may differ.
