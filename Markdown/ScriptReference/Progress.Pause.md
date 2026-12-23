---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Pause.html"
source_sha256: 6c22061dcb5cd21c0ccb9e42d7a67164e060aa37cfd3baeebd2f9f7debfb5040
---

# [Progress](Progress.md).Pause

## Declaration

```csharp
public static bool Pause(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**bool**
True if the task is paused, false if it cannot be paused.

### Description

Pauses a runnning progress indicator, and invokes the pause callback for its task.

You can only call this method if a pause callback has been registered for the specified **id**.  
Additional resources: [Progress.RegisterPauseCallback](Progress.RegisterPauseCallback.md), [Progress.UnregisterPauseCallback](Progress.UnregisterPauseCallback.md), [Progress.Resume](Progress.Resume.md).
