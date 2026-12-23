---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTimingManager.GetVSyncsPerSecond.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTimingManager.GetVSyncsPerSecond.html"
source_sha256: d018eef4ab995b7bf124608ba46707a33dc8e48431e72ebc6e1138e0138c78f4
---

# [FrameTimingManager](FrameTimingManager.md).GetVSyncsPerSecond

## Declaration

```csharp
public static float GetVSyncsPerSecond();
```

### Returns

**float**
Number of vsyncs per second of the current platform.

### Description

This returns the number of vsyncs per second on the current platform, used to interpret timing results. If the platform does not support returning this value it will return 0.
