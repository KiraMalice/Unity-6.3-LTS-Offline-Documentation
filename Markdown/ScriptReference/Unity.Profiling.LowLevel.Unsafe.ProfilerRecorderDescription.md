---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.html"
source_sha256: e906b7383e8fcebfd2a32fa475a2e9c027297cb204bf089ea5a8b794462ba963
---

# ProfilerRecorderDescription

struct in
Unity.Profiling.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Gets the description of a Profiler metric.

Provides information about Profiler metrics that are accessible with the [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).
Use [Name](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Name.md) and [Category](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Category.md) to create an instance of [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).

```csharp
using System.Collections.Generic;
using System.Text;
using UnityEngine;
using Unity.Profiling;
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    struct StatInfo
    {
        public ProfilerCategory Cat;
        public string Name;
        public ProfilerMarkerDataUnit Unit;
    }

    static unsafe void EnumerateProfilerStats()
    {
        var availableStatHandles = new List<ProfilerRecorderHandle>();
        ProfilerRecorderHandle.GetAvailable(availableStatHandles);

        var availableStats = new List<StatInfo>(availableStatHandles.Count);
        foreach (var h in availableStatHandles)
        {
            var statDesc = ProfilerRecorderHandle.GetDescription(h);
            var statInfo = new StatInfo()
            {
                Cat = statDesc.Category,
                Name = statDesc.Name,
                Unit = statDesc.UnitType
            };
            availableStats.Add(statInfo);
        }
        availableStats.Sort((a, b) =>
        {
            var result = string.Compare(a.Cat.ToString(), b.Cat.ToString());
            if (result != 0)
                return result;

            return string.Compare(a.Name, b.Name);
        });

        var sb = new StringBuilder("Available stats:\n");
        foreach (var s in availableStats)
        {
            sb.AppendLine($"{(int)s.Cat}\t\t - {s.Name}\t\t - {s.Unit}");
        }

        Debug.Log(sb.ToString());
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Category](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Category.md) | Gets the ProfilerCategory value of the Profiler metric. |
| [DataType](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.DataType.md) | Gets the data value type of the Profiler metric. |
| [Flags](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Flags.md) | Profiler marker flags of the metric. |
| [Name](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Name.md) | The name of the Profiler metric. |
| [NameUtf8](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.NameUtf8.md) | The name of the Profiler metric as a pointer to UTF-8 byte array. |
| [NameUtf8Len](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.NameUtf8Len.md) | Name length excluding null terminator. |
| [UnitType](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.UnitType.md) | Gets the data unit type of the Profiler metric. |
