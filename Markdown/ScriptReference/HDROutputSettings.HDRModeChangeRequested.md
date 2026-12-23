---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings.HDRModeChangeRequested.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings.HDRModeChangeRequested.html"
source_sha256: d6dfee9be768cf7fa7bb1784f5a1f9e11f3137eb0b5c235e5c43f89819c9c373
---

# [HDROutputSettings](HDROutputSettings.md).HDRModeChangeRequested

## Declaration

```csharp
public bool HDRModeChangeRequested;
```

### Description

Describes whether the user has requested to change the HDR Output Mode. It is `true` if this is the case, and `false` otherwise.

Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
