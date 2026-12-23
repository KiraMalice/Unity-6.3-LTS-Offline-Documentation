---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-maxFullFrameToneMapLuminance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-maxFullFrameToneMapLuminance.html"
source_sha256: 9d379b388f15a2d8a201299aa51726a1b3ce920a5a125e94d02d27bde39b8174
---

# [HDROutputSettings](HDROutputSettings.md).maxFullFrameToneMapLuminance

## Declaration

```csharp
public int maxFullFrameToneMapLuminance;
```

### Description

Maximum input luminance at which gradation is preserved even when the entire screen is bright.

Measured in nits. This value is -1 if Unity cannot obtain a value from the HDR display.
Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
