---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Resume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Resume.html"
source_sha256: 44f0a4959d47a94507f7042e1b5ce1842e3f3b71f4141920247334d1ff822d6b
---

# [Progress](Progress.md).Resume

## Declaration

```csharp
public static bool Resume(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**bool**
True if the task resumes, false if it cannot resume.

### Description

Resumes a paused progress indicator, and invokes the pause callback for the associated task.

You can only call this method if a pause callback has been registered for the specified **id**.  
Additional resources: [Progress.RegisterPauseCallback](Progress.RegisterPauseCallback.md), [Progress.UnregisterPauseCallback](Progress.UnregisterPauseCallback.md), [Progress.Pause](Progress.Pause.md).
