---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.SetRemainingTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.SetRemainingTime.html"
source_sha256: 61928a3acb52cf2d973192671daeb4b4b0299a883cd1bf50d83244887dfca4d3
---

# [Progress](Progress.md).SetRemainingTime

## Declaration

```csharp
public static void SetRemainingTime(int id,
long seconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| seconds | The progress indicator's remaining time, in seconds. |

### Description

Sets the progress indicator's remaining time, in seconds.

Call this function to set the progress indicator's remaining time. When this function is called, the system stops automatically computing the estimated remaining time. To use automatic computation again, you need to call the function [Progress.ClearRemainingTime](Progress.ClearRemainingTime.md).
