---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.ShowDetails.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.ShowDetails.html"
source_sha256: 36eae653ae5f0d7338e1499010f0908277217ca78cd77729b53a8e9cc6980dc8
---

# [Progress](Progress.md).ShowDetails

## Declaration

```csharp
public static void ShowDetails(bool shouldReposition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shouldReposition | To place the window in the bottom right corner of the main Editor window, pass True. To restore the last window position, pass False. |

### Description

Opens the progress window for background tasks.

You can use this window to monitor all running progress indicators and finished tasks. You can also use it to cancel any running progress indicator's associated task.
