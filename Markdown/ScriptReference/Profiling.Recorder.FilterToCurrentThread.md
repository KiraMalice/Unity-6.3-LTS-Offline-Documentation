---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder.FilterToCurrentThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder.FilterToCurrentThread.html"
source_sha256: 667cf2f9e4b90b63f80861c0c02c4bcb761f99fd867fa25b0bae1c0ffd448134
---

# [Recorder](Profiling.Recorder.md).FilterToCurrentThread

## Declaration

```csharp
public void FilterToCurrentThread();
```

### Description

Configures the recorder to only collect data from the current thread.

By default, a Recorder collects samples from its corresponding Sampler regardless of which thread those samples occur on. Call this function to limit sample collection to the current thread only.  
  
Limiting sample collection to the current thread is particularly useful when performing tests with very commonly-used samplers (such as GC.Alloc), as ensuring that background threads are not active during the test can be difficult.  
  
Reset the Recorder to collect samples from all threads by calling [Recorder.CollectFromAllThreads](Profiling.Recorder.CollectFromAllThreads.md).  
  
Note that when you have more than one Recorder object for the same Sampler, this filter setting affects all of them. If all of these Recorder instances are destroyed, any new Recorder instances obtained for the Sampler revert to the default behavior and collect samples from all threads. However, because it is difficult to predict the timing of object destruction, always call [Recorder.CollectFromAllThreads](Profiling.Recorder.CollectFromAllThreads.md) to reset sample collection.
