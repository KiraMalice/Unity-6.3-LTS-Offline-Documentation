---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings.SetPaperWhiteInNits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings.SetPaperWhiteInNits.html"
source_sha256: d232331679b9ed70993313126b52b16b9280af15f9684ca7a6c1eace82a2c349
---

**Method group is Obsolete**

# [HDROutputSettings](HDROutputSettings.md).SetPaperWhiteInNits

## Declaration

```csharp
Obsolete 


public static void SetPaperWhiteInNits(float paperWhite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paperWhite | The brightness of paper white in nits. |

### Description

Sets the base luminance of a white paper surface in nits or candela per square meter (cd/m2).

The base luminance of a white paper surface in nits or candela per square meter (cd/m2). Unity uses this value if [HDROutputSettings.automaticHDRTonemapping](HDROutputSettings-automaticHDRTonemapping.md) is true. The higher this value, the brighter the resulting image appears on the HDR display.  
  
This method has been deprecated. Please use [HDROutputSettings.paperWhiteNits](HDROutputSettings-paperWhiteNits.md) instead.
