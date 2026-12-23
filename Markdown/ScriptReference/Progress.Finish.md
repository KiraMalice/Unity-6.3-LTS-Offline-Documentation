---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Finish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Finish.html"
source_sha256: e0425e0320a3a995a00bae6e916ef1c44cca4d63176f22a8251f10a0ef0ea14b
---

# [Progress](Progress.md).Finish

## Declaration

```csharp
public static void Finish(int id,
Progress.Status status);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| status | The status of the associated task when the progress indicator finishes. Indicates whether the task succeeded, failed, or was canceled. |

### Description

Marks the progress indicator as finished.

The system removes finished progress indicators unless they are sticky. Sticky progress indicators display progress information even after their associated tasks are complete. The system does not remove them automatically.
