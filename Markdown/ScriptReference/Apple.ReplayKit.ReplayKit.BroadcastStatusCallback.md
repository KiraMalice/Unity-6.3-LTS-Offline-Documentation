---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit.BroadcastStatusCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit.BroadcastStatusCallback.html"
source_sha256: fc231c9fe0a3c822545b2ec7b958f69157e53f3f56a1ec4282e2af51c786d4be
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).BroadcastStatusCallback

## Declaration

```csharp
Obsolete 


public delegate void BroadcastStatusCallback(bool hasStarted,
string errorMessage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hasStarted | This parameter will be true if the broadcast started successfully and false in the event of an error. |
| errorMessage | In the event of failure to start a broadcast, this parameter contains the associated error message. |

### Description

Function called at the completion of broadcast startup.
