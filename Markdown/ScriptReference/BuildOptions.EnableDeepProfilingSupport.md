---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.EnableDeepProfilingSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.EnableDeepProfilingSupport.html"
source_sha256: 1649e27d555e3aaa4a54dc376b837a87268569b8c84224aabb3e2abba35bf558
---

# [BuildOptions](BuildOptions.md).EnableDeepProfilingSupport

## Declaration

```csharp

```

### Description

Enables Deep Profiling support in the Player.

Deep profiling allows to instrument all C# method calls.  
  
**Note:** Enabling the `EnableDeepProfilingSupport` option might significantly slow down the Player, compared to one built with this option disabled. When enabled, additional checks are inserted at the beginning and end of every C# method. These checks continually test if the Player is currently profiled in Deep Profile mode or not, which adds some overhead to their execution time. If the Player is indeed profiled in Deep Profile mode, the method execution time is recorded, which adds some additional overhead. The overhead will not be fully attributed to the method that has been instrumented like this, but will affect the recorded execution time of the calling method as well.
