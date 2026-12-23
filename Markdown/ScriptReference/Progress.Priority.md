---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Priority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Priority.html"
source_sha256: 028ee509510a830328a5bb753444dd139274527b8dafb1b828944d2abcddb6b1
---

# Priority

enumeration

## Declaration

```csharp

```

### Description

An enumeration that defines task priorities.

Progress indicators are sorted by priority, from highest to lowest. Priorities also determine the visual behavior of progress indicators.
Each item in this enumeration defines the threshold value for each priority level. For example, [Low](Progress.Priority.Low.md) is 2 and [Normal](Progress.Priority.Normal.md) is 6, so values between 2 and 5 are [Low](Progress.Priority.Low.md) priorities.

### Properties

| Property | Description |
| --- | --- |
| [Unresponsive](Progress.Priority.Unresponsive.md) | An unresponsive task is always shown as unresponsive. |
| [Idle](Progress.Priority.Idle.md) | An idle priority task cannot be unresponsive, and is not displayed in the global progress bar. |
| [Low](Progress.Priority.Low.md) | A low priority task cannot be unresponsive, but is displayed in the global progress bar. |
| [Normal](Progress.Priority.Normal.md) | A normal priority task can be unresponsive, and is displayed in the global progress bar. |
| [High](Progress.Priority.High.md) | A high priority task can be unresponsive, and is displayed in the global progress bar. |
