---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.AddFramesFromFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.AddFramesFromFile.html"
source_sha256: c878c400e57ef5fa94221987fc00e40634e841a78f5f6ccdd543c1ed4b91644c
---

# [Profiler](Profiling.Profiler.md).AddFramesFromFile

## Declaration

```csharp
public static void AddFramesFromFile(string file);
```

### Parameters

| Parameter | Description |
| --- | --- |
| file | The name of the file containing the frame data, including extension. |

### Description

Displays the recorded profile data in the profiler.

The Profiler appends the loaded data after the last frame in its buffer.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        Profiler.AddFramesFromFile("mylog.raw"); // or mylog.data
    }
}
```

Additional resources: [Profiler](../Manual/Profiler.md).
