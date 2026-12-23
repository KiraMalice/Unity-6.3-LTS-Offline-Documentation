---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-paperWhiteNits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-paperWhiteNits.html"
source_sha256: 17abb3cbc6a5aa1bf71b505fd9db6cc2387f906dcf4b6a00a36beeea520ea971
---

# [HDROutputSettings](HDROutputSettings.md).paperWhiteNits

## Declaration

```csharp
public float paperWhiteNits;
```

### Description

The base luminance of a white paper surface in nits or candela per square meter (cd/m2).

This value is used if [HDROutputSettings.automaticHDRTonemapping](HDROutputSettings-automaticHDRTonemapping.md) is true. The higher this value, the brighter the resulting image appears on the HDR display.  
  
Unity only uses this value if [HDROutputSettings.automaticHDRTonemapping](HDROutputSettings-automaticHDRTonemapping.md) is true and HDR is active on the display.  
  
Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
