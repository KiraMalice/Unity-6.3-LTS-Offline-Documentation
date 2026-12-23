---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-buildWithDeepProfilingSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-buildWithDeepProfilingSupport.html"
source_sha256: 1f38d862639d488d40408e37fa1deca477cde83e14be47c089da240a3e072421
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).buildWithDeepProfilingSupport

## Declaration

```csharp
public static bool buildWithDeepProfilingSupport;
```

### Description

Enables Deep Profiling support in the Player.

Allow the Profiler to process all your script code and record every function call, returning detailed profiling data.  
  
**Note:**
A Player might run significantly slower if `EnableDeepProfilingSupport` is enabled.  
  
When this option is enabled, additional checks are inserted at the beginning and end of every C# Method. These checks will continually test if the Player is currently profiled in Deep Profile mode or not, which adds some overhead to their execution time. If the Player is indeed profiled in Deep Profile mode, the time to execute the method is going to be recorded, which adds some additional overhead. The overhead will not be fully attributed to the method that has been instrumented like this, but will affect the recorded execution time of the calling method as well. You can also set this property in the Unity Editor using the [Deep Profiling](../Manual/build-profiles-reference.md#shared-build-settings) setting on the **Build Profiles** window.  
  
Additional resources: [BuildOptions.EnableDeepProfilingSupport](BuildOptions.EnableDeepProfilingSupport.md).
