---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings.html"
source_sha256: 2a7551fac67dfe77854bea09a77196ec7375ea7228bf6489bb440f6dc3c7d96d
---

# HDROutputSettings

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides access to HDR display settings and information.

### Static Properties

| Property | Description |
| --- | --- |
| [displays](HDROutputSettings-displays.md) | The list of currently connected displays with possible HDR availability. |
| [main](HDROutputSettings-main.md) | The HDROutputSettings for the main display. |

### Properties

| Property | Description |
| --- | --- |
| [active](HDROutputSettings-active.md) | Describes whether HDR output is currently active on the display. It is true if this is the case, and @@false@ otherwise. |
| [automaticHDRTonemapping](HDROutputSettings-automaticHDRTonemapping.md) | Describes whether Unity performs HDR tonemapping automatically. |
| [available](HDROutputSettings-available.md) | Describes whether HDR is currently available on your primary display and that you have HDR enabled in your Unity Project. It is true if this is the case, and false otherwise. |
| [displayColorGamut](HDROutputSettings-displayColorGamut.md) | The ColorGamut used to output to the active HDR display. |
| [format](HDROutputSettings-format.md) | The RenderTextureFormat of the display buffer for the active HDR display. |
| [graphicsFormat](HDROutputSettings-graphicsFormat.md) | The GraphicsFormat of the display buffer for the active HDR display. |
| [HDRModeChangeRequested](HDROutputSettings.HDRModeChangeRequested.md) | Describes whether the user has requested to change the HDR Output Mode. It is true if this is the case, and false otherwise. |
| [maxFullFrameToneMapLuminance](HDROutputSettings-maxFullFrameToneMapLuminance.md) | Maximum input luminance at which gradation is preserved even when the entire screen is bright. |
| [maxToneMapLuminance](HDROutputSettings-maxToneMapLuminance.md) | Maximum input luminance at which gradation is preserved when 10% of the screen is bright. |
| [minToneMapLuminance](HDROutputSettings-minToneMapLuminance.md) | Minimum input luminance at which gradation is identifiable. |
| [paperWhiteNits](HDROutputSettings-paperWhiteNits.md) | The base luminance of a white paper surface in nits or candela per square meter (cd/m2). |

### Public Methods

| Method | Description |
| --- | --- |
| [RequestHDRModeChange](HDROutputSettings.RequestHDRModeChange.md) | Use this function to request a change in the HDR Output Mode and in the value of HDROutputSettings.active. |
