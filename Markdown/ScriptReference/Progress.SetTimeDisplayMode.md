---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.SetTimeDisplayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.SetTimeDisplayMode.html"
source_sha256: b80c2ba8428d93b1004cb95faf68ccea43a8b0e0ecc62139fa0be9fe576158dd
---

# [Progress](Progress.md).SetTimeDisplayMode

## Declaration

```csharp
public static void SetTimeDisplayMode(int id,
Progress.TimeDisplayMode displayMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| displayMode | The progress indicator's time display mode. |

### Description

Set a progress indicator's time display mode.

The time display mode indicates what kind of time information the Progress window displays. If at least one active progress indicator is set to [ShowRemainingTime](Progress.TimeDisplayMode.ShowRemainingTime.md), the main progress bar displays the [global remaining time](Progress-globalRemainingTime.md).
