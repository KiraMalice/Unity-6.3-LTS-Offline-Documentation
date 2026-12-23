---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.Finish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.Finish.html"
source_sha256: e9d68cf9c059600008b9f6d5bf0f9e8be2add2ddec9fc9d5469a6b0c6a5543ea
---

# [Progress.Item](Progress.Item.md).Finish

## Declaration

```csharp
public void Finish(Progress.Status finishedStatus);
```

### Parameters

| Parameter | Description |
| --- | --- |
| finishedStatus | The status of the associated task when the progress indicator finishes. Indicates whether the task succeeded, failed, or was canceled. |

### Description

Marks the progress indicator as finished.

The system removes finished progress indicators unless they are sticky. Sticky progress indicators display progress information even after their associated tasks are complete. The system does not remove them automatically.  
  
Additional resources: [Progress.Finish](Progress.Finish.md).
