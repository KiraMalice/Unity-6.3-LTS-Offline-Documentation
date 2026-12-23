---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.SetScreenshotCaptureFrameInterval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.SetScreenshotCaptureFrameInterval.html"
source_sha256: ec0cb8daa977a307f2ec423ea8da4c70ece6e8baed5bfa553ae576fb85882532
---

# [Profiler](Profiling.Profiler.md).SetScreenshotCaptureFrameInterval

## Declaration

```csharp
public static void SetScreenshotCaptureFrameInterval(int frames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| frames | The number of frames until the next screenshot. |

### Description

Alter the rate that the Profiler takes a new screenshot for capture list thumbnails.

By default, the Profiler takes a screenshot every 15 frames to be used when the profiling session is saved to disk. Use this function to alter how frequently that happens.  
  
For example, set the value to 1 to screenshot every frame, to make sure the saved thumbnail is the most up-to date. Set to 0 or a negative number to disable the functionality.
