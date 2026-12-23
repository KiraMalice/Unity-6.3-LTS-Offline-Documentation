---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ProcessService.EnableProfileConnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ProcessService.EnableProfileConnection.html"
source_sha256: 54ccfd09263c8731feb9f8c498efa45740ca6479076fcbfa40e035d52741fd2d
---

# [ProcessService](MPE.ProcessService.md).EnableProfileConnection

## Declaration

```csharp
public static int EnableProfileConnection(string dataPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dataPath | Where to save profiling data. Normally this is set to [Application.dataPath](Application-dataPath.md). |

### Returns

**int**
Greater than 0 if successful.

### Description

Enables a connection to the Profiler. The standalone Profiler uses this method.
