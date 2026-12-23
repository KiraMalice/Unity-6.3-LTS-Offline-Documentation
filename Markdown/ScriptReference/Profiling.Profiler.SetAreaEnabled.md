---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.SetAreaEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.SetAreaEnabled.html"
source_sha256: 8de2e24a79dab2da0cecce14460b47af4169957aae9ccb2313bd853603ebc4a8
---

# [Profiler](Profiling.Profiler.md).SetAreaEnabled

## Declaration

```csharp
public static void SetAreaEnabled(Profiling.ProfilerArea area,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| area | The area you want to enable or disable. |
| enabled | Enable or disable the collection of data for this area. |

### Description

Enable or disable a given [ProfilerArea](Profiling.ProfilerArea.md).

Disable an area to stop it emitting stats and samples. Disabling areas that you are not interested in is a way to reduce profiler overhead. If you turn an area back on after you profile a frame with a disabled [ProfilerArea](Profiling.ProfilerArea.md), this only turns on collection for subsequent frames.  
  
To disable or enable an area, close or open the corresponding chart in the [ProfilerWindow](ProfilerWindow.md), or call this method.  
  
**Note**: If the [ProfilerWindow](ProfilerWindow.md) is open when starting to profile, it will override the enabled/disabled areas to reflect which charts are open at the time.  
  
To query the current state of an area, use [Profiler.GetAreaEnabled](Profiling.Profiler.GetAreaEnabled.md).  
  
Setting [ProfilerArea.CPU](Profiling.ProfilerArea.CPU.md) is essentially the same as setting [Profiler.enabled](Profiling.Profiler-enabled.md), since some other areas depend on CPU sample collection and it is also handling the frame ticks.
