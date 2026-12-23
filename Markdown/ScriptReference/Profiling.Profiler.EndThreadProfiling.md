---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.EndThreadProfiling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.EndThreadProfiling.html"
source_sha256: 61d349c70edf186fd477942916b63422a814c2a3186d1b5e337e9ac6c0cabf6b
---

# [Profiler](Profiling.Profiler.md).EndThreadProfiling

## Declaration

```csharp
public static void EndThreadProfiling();
```

### Description

Frees the internal resources used by the Profiler for the thread.

Profiler allocates memory to store information about the thread. To free that memory use *EndThreadProfiling*.
Once called, Profiler stops collecting any data on the thread.  
  
**Note:**
Calling this method on an internal Unity thread (such as main thread, render thread or job system threads) has no effect.

```csharp
using UnityEngine;
using UnityEngine.Profiling;
using System.Threading;

public class ExampleClass : MonoBehaviour
{
    CustomSampler sampler;
    void Start()
    {
        sampler = CustomSampler.Create("MyCustomSampler");
        var thread = new Thread(MyThreadFunc) { IsBackground = true };
        thread.Start();
    }

    void MyThreadFunc()
    {
        Profiler.BeginThreadProfiling("My threads", "My thread 1");
        // Now samples will show up in the profiler timeline view
        for (int i = 0; i < 10; i++)
        {
            sampler.Begin();
            // ...
            sampler.End();
        }

        // Unregister the thread before exit
        Profiler.EndThreadProfiling();
    }
}
```

Additional resources: [Profiler.BeginThreadProfiling](Profiling.Profiler.BeginThreadProfiling.md), [CustomSampler](Profiling.CustomSampler.md).
