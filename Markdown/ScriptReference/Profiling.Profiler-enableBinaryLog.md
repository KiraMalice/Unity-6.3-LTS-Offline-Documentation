---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-enableBinaryLog.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-enableBinaryLog.html"
source_sha256: 18a58a1e18815f5903e5939c702d6f0069577a07cd0012b1476da61bb659c5b1
---

# [Profiler](Profiling.Profiler.md).enableBinaryLog

## Declaration

```csharp
public static bool enableBinaryLog;
```

### Description

Enables the logging of profiling data to a file.

When enabled, the Unity player saves profiling data to the file specified in the [Profiler.logFile](Profiling.Profiler-logFile.md) file. The player automatically assigns the file extension, “.raw” to this log file. You can load this file in the Unity Editor using the Profiler window to view the data.  
  
You must also set [Profiler.enabled](Profiling.Profiler-enabled.md) to `true`.
If the buffer is too small to output the profiler data you will see a message in the debug log "Skipping profile frame. Receiver can not keep up with the amount of data sent".
Use [Profiler.maxUsedMemory](Profiling.Profiler-maxUsedMemory.md) to raise the buffer memory.  
  
**Note:** In the following example, on the WebGL platform, the log file is outputted to a path like the following: `/idbfs/some-hash/profiler.raw`. To find this file, use your browser's developer tools. You can also
use `File.Open` with the same path that you used to load the data, and use [UnityWebRequest.Post](Networking.UnityWebRequest.Post.md) to send it to a web server.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;
using System.IO;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(RunProfiler());
    }

    IEnumerator RunProfiler()
    {
        // Specify the profiler output file
        Profiler.logFile = Path.Join(Application.persistentDataPath, "mylog.raw");
        Profiler.enableBinaryLog = true;
        // Start profiler
        Profiler.enabled = true;
        // Optional, if more memory is needed for the buffer
        Profiler.maxUsedMemory = 256 * 1024 * 1024;

        // Run profiling for 5 seconds
        yield return new WaitForSeconds(5.0f);

        // Stop profiler
        Profiler.enabled = false;
        // It is important to change the log file so it can be opened
        Profiler.logFile = "";
    }
}
```
