---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerCategoryInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerCategoryInfo.html"
source_sha256: e5b51fc7f6341635017eaf547527ab368841480e4cddd67786dbbe6e793116ab
---

# ProfilerCategoryInfo

struct in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

Category information descriptor structure.

Contains the full information about a Profiler category such as its name, color, id, and flags.
Use with [FrameDataView.GetAllCategories](Profiling.FrameDataView.GetAllCategories.md) and [FrameDataView.GetCategoryInfo](Profiling.FrameDataView.GetCategoryInfo.md) to get information on the available Profiler categories.

```csharp
using System;
using System.Collections.Generic;
using UnityEditor.Profiling;
using Unity.Profiling;

public class Example
{
    public static void GetAllBuiltinProfilerCategories(FrameDataView frameDataView, List<ProfilerCategoryInfo> unityProfilerCategories)
    {
        unityProfilerCategories.Clear();
        var infos = new List<ProfilerCategoryInfo>();
        frameDataView.GetAllCategories(infos);
        foreach (var info in infos)
        {
            if (info.flags.HasFlag(ProfilerCategoryFlags.Builtin))
            {
                unityProfilerCategories.Add(info);
            }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [color](Profiling.ProfilerCategoryInfo-color.md) | The color of the Profiler category, as a Color32. |
| [flags](Profiling.ProfilerCategoryInfo-flags.md) | Flags for showing if the Category is user defined or built into Unity. |
| [id](Profiling.ProfilerCategoryInfo-id.md) | Id used by Unity for tracking the Category. |
| [name](Profiling.ProfilerCategoryInfo-name.md) | The name used by Unity for the Category. |
