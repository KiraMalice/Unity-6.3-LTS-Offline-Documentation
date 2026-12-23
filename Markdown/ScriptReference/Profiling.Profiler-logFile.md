---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-logFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-logFile.html"
source_sha256: 5ba89934c436c708fc6a98af778b2ac3c97775056d7d9a8630fc4c555a59cd83
---

# [Profiler](Profiling.Profiler.md).logFile

## Declaration

```csharp
public static string logFile;
```

### Description

Specifies the file to use when writing profiling data.

In addition to specifying a valid file path, you must set both [Profiler.enabled](Profiling.Profiler-enabled.md) and [Profiler.enableBinaryLog](Profiling.Profiler-enableBinaryLog.md) to `true` in order to save profiling information. Specifying a new valid file path while [Profiler.enableBinaryLog](Profiling.Profiler-enableBinaryLog.md) is `true` will save profiling information to that file instead. If a `null` or an empty path is passed [Profiler.enableBinaryLog](Profiling.Profiler-enableBinaryLog.md) will automatically be set to `false`.  
  
When using the relative log file path, the directory on each platform is set to [Application.dataPath](Application-dataPath.md), apart from WebGL, which uses [Application.persistentDataPath](Application-persistentDataPath.md).  
  
If the buffer is too small to output the profiler data you will see a message in the debug log "Skipping profile frame. Receiver can not keep up with the amount of data sent".
Use [Profiler.maxUsedMemory](Profiling.Profiler-maxUsedMemory.md) to raise the buffer memory.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Profiler.logFile = "mylog"; //Also supports passing "myLog.raw"
        Profiler.enableBinaryLog = true;
        Profiler.enabled = true;

        // Optional, if more memory is needed for the buffer
        Profiler.maxUsedMemory = 256 * 1024 * 1024;

        // ...

        // Optional, to close the file when done
        Profiler.enabled = false;
        Profiler.logFile = "";

        // To start writing to a new log file
        Profiler.logFile = "myOtherLog";
        Profiler.enabled = true;
        // ...
    }
}
```
