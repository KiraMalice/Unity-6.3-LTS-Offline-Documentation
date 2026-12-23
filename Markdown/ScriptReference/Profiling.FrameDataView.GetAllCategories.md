---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetAllCategories.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetAllCategories.html"
source_sha256: 9a9de2c1ff55be648002de3a806afb883582543a14faf2df1fe97bc220ef3d0e
---

# [FrameDataView](Profiling.FrameDataView.md).GetAllCategories

## Declaration

```csharp
public void GetAllCategories(List<ProfilerCategoryInfo> categoryInfoList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| categoryInfoList | List filled with ProfilerCategoryInfo. |

### Description

Gets all the available Profiler Categories for the current profiling session.

Use to retrieve all the Profiler category information for the current Profiling session.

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
