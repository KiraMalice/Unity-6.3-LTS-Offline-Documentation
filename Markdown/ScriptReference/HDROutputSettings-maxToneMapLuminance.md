---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-maxToneMapLuminance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-maxToneMapLuminance.html"
source_sha256: 849e90a6bc17bdc0f8e1d90819e127f4335b59b4d9880a9568ebc6b885847d89
---

# [HDROutputSettings](HDROutputSettings.md).maxToneMapLuminance

## Declaration

```csharp
public int maxToneMapLuminance;
```

### Description

Maximum input luminance at which gradation is preserved when 10% of the screen is bright.

Measured in nits. This value is -1 if Unity cannot obtain a value from the HDR display.
Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
