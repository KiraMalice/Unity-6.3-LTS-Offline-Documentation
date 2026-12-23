---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetRemainingTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetRemainingTime.html"
source_sha256: d2d035dacafbdac14749e78fe15ed01c78d19bf0f75adfcee5c5e47c62338a88
---

# [Progress](Progress.md).GetRemainingTime

## Declaration

```csharp
public static long GetRemainingTime(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**long**
The number of seconds remaining.

### Description

Gets a progress indicator's remaining time, in seconds.

If the remaining time is not set manually, Unity computes it automatically. Unity computes a progress indicator's remaining time based on the average of the last five updates of its current running time, and progress. This helps prevent large fluctuations in the displayed value, and results in smoother progress reporting.
