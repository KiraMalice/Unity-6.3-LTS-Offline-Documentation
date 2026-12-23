---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ForceToDesiredWorkerCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ForceToDesiredWorkerCount.html"
source_sha256: 28ce79406c1d77481744740977e2d3bfe92360595743db29764d9576ab108c3e
---

# [AssetDatabase](AssetDatabase.md).ForceToDesiredWorkerCount

## Declaration

```csharp
public static void ForceToDesiredWorkerCount();
```

### Description

Forces the Editor to use the desired amount of worker processes by either spawning new worker processes or shutting down idle worker processes.

Unity starts new import worker processes, or shuts down idle import worker processes, until the number of worker processes matches [AssetDatabase.DesiredWorkerCount](AssetDatabase.DesiredWorkerCount.md).  
  
This method blocks the calling thread until the number of worker processes matches the desired worker count. Unity only shuts down worker processes that are idle, so if there are more worker processes than the desired count, this method waits for the extra workers to finish importing.  
  
Call this method only after the Asset Database starts.
