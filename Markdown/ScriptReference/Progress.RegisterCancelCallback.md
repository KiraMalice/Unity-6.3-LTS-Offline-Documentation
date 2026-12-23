---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.RegisterCancelCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.RegisterCancelCallback.html"
source_sha256: db11cfa59e5b24977580732361dd38b832399b143176af2287bb88a096c6a825
---

# [Progress](Progress.md).RegisterCancelCallback

## Declaration

```csharp
public static void RegisterCancelCallback(int id,
Func<bool> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| callback | The function called when a request to cancel a progress indicator's associated task is made. The function returns true if it actually cancelled the task. |

### Description

Registers a callback that is called when the user requests to cancel a running progress indicator's associated task.

Additional resources: [Progress.Cancel](Progress.Cancel.md), [Progress.UnregisterCancelCallback](Progress.UnregisterCancelCallback.md).
