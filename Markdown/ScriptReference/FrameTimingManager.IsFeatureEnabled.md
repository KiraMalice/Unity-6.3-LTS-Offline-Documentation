---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTimingManager.IsFeatureEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTimingManager.IsFeatureEnabled.html"
source_sha256: 6e185e3dc340513754d22f47798417977031c0aa5aa6879ad3b66e5ef66d5ebf
---

# [FrameTimingManager](FrameTimingManager.md).IsFeatureEnabled

## Declaration

```csharp
public static bool IsFeatureEnabled();
```

### Returns

**bool**
Whether frame timing statistics are enabled.

### Description

Check if frame timing statistics are enabled.

When enabled, the player collects CPU and GPU frame timing statistics that can be accessed using [CaptureFrameTimings](FrameTimingManager.CaptureFrameTimings.md).  
  
**Note:** The FrameTimingManager is always active on Development Player builds. However, to use this feature in release Player builds, go to **Edit** > **Project Settings** > **Player** and enable the **Frame Timing Stats** property. If you enable the feature in settings, it’ll remain active whether or not you need it at a specific point in time.
