---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Sampler.GetNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Sampler.GetNames.html"
source_sha256: b1cc0a8345589d36fe7d8aaeec79e484951551f1678376588fbd662b93fe0101
---

# [Sampler](Profiling.Sampler.md).GetNames

## Declaration

```csharp
public static int GetNames(List<string> names);
```

### Parameters

| Parameter | Description |
| --- | --- |
| names | Preallocated list the Sampler names are written to. Or *null* if you want to get number of Samplers only. |

### Returns

**int**
Number of active Samplers.

### Description

Returns number and names of all registered Profiler labels.

Use **GetNames** to get a number of available Samplers and fill the *names* list parameter with their names.  
  
**Note:** At the moment all built-in counters are available only in the Editor and Development Players. **GetNames** in non-Development Players returns returns 0 and empty list.
