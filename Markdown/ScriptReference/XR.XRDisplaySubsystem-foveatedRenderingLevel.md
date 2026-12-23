---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-foveatedRenderingLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-foveatedRenderingLevel.html"
source_sha256: 86f2b2a503475467bd5462db9c57af2dec321ba13e2324ccf97984c58147841f
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).foveatedRenderingLevel

## Declaration

```csharp
public float foveatedRenderingLevel;
```

### Description

Controls the intensity of the foveated rendering system.

Valid range is 0.0 to 1.0. A value of 0.0 will disable foveated rendering. A value of 1.0 will apply the maximum strength allowed by the platform and will usually provide the best GPU performance improvement. Changes to this value take effect the next time the scene begins rendering.
