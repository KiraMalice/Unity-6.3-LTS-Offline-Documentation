---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-minToneMapLuminance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-minToneMapLuminance.html"
source_sha256: 1d66b63bd9b3410decbd9e5a5d20f0604c805a67463438d1ff45affc80e65b3e
---

# [HDROutputSettings](HDROutputSettings.md).minToneMapLuminance

## Declaration

```csharp
public int minToneMapLuminance;
```

### Description

Minimum input luminance at which gradation is identifiable.

Measured in nits. This value is -1 if Unity cannot obtain a value from the HDR display.
Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
