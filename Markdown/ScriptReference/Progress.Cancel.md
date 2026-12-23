---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Cancel.html"
source_sha256: cdf73ac0578c8f8c2eeb4e73c82d08c5a6ec1508850aff17f83fd782d364c014
---

# [Progress](Progress.md).Cancel

## Declaration

```csharp
public static bool Cancel(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**bool**
True if the associated task is cancelled, false if it cannot be cancelled.

### Description

Cancels a runnning progress indicator, and invokes the cancel callback for the associated task.

You can only call this method if a cancel callback has been registered for the specified **id**.  
Additional resources: [Progress.RegisterCancelCallback](Progress.RegisterCancelCallback.md), [Progress.UnregisterCancelCallback](Progress.UnregisterCancelCallback.md).
