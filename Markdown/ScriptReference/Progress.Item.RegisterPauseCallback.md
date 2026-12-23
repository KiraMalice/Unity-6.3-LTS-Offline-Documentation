---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.RegisterPauseCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.RegisterPauseCallback.html"
source_sha256: ab3ff466aaecbd2787a10b927b39dd68645ef48c05bd74a130cafceb61b807e0
---

# [Progress.Item](Progress.Item.md).RegisterPauseCallback

## Declaration

```csharp
public void RegisterPauseCallback(Func<bool,bool> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | This function is called when a progress indicator's task is paused. It takes a boolean parameter that specifies whether the task needs to pause or resume. When the value is true, the task needs to pause. When the value is false, the task needs to resume. The function returns true if it actually performed the requested action. |

### Description

Registers a callback that is called when a user pauses a running progress indicator's task.

Additional resources: [Progress.RegisterPauseCallback](Progress.RegisterPauseCallback.md), [Progress.Item.UnregisterPauseCallback](Progress.Item.UnregisterPauseCallback.md), [Progress.Item.Pause](Progress.Item.Pause.md).
