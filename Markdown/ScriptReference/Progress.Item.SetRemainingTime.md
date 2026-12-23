---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.SetRemainingTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.SetRemainingTime.html"
source_sha256: 1451f29ad8a0fccc856183bd931d388818383a5b3df505ba7c2bf8d96384d125
---

# [Progress.Item](Progress.Item.md).SetRemainingTime

## Declaration

```csharp
public void SetRemainingTime(long seconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| seconds | The progress indicator's remaining time, in seconds. |

### Description

Sets the progress indicator's remaining time, in seconds.

When you call this function, the system sets the progress indicator's remaining time. It stops automatically computing the estimated remaining time. To use automatic computation again, call the function [Progress.Item.ClearRemainingTime](Progress.Item.ClearRemainingTime.md).  
  
Additional resources: [Progress.SetRemainingTime](Progress.SetRemainingTime.md), [Progress.Item.remainingTime](Progress.Item-remainingTime.md), [Progress.Item.ClearRemainingTime](Progress.Item.ClearRemainingTime.md).
