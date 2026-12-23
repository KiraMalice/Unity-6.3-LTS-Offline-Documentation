---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.RegisterPauseCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.RegisterPauseCallback.html"
source_sha256: 42848f13fc5f278cf672665f32fb66fad581ff70dc80e644389d5460c5a37db1
---

# [Progress](Progress.md).RegisterPauseCallback

## Declaration

```csharp
public static void RegisterPauseCallback(int id,
Func<bool,bool> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| callback | This function is called when a request to pause or resume the progress indicator's task is made. It takes a boolean parameter that specifies whether the task needs to pause or resume. When the value is true, the task needs to pause. When the value is false, the task needs to resume. The function returns true if it actually performed the requested action. |

### Description

Registers a callback that is called when the user requests to pause or resume a running progress indicator's task.

Additional resources: [Progress.Pause](Progress.Pause.md), [Progress.Resume](Progress.Resume.md), [Progress.UnregisterPauseCallback](Progress.UnregisterPauseCallback.md).
