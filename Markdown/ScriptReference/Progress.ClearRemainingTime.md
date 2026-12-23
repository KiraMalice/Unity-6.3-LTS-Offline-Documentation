---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.ClearRemainingTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.ClearRemainingTime.html"
source_sha256: 4b3abf6c6dc0e292ab7a2be7fda2e1274b33a29122b3a44657f5193d071ecee2
---

# [Progress](Progress.md).ClearRemainingTime

## Declaration

```csharp
public static void ClearRemainingTime(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Description

Resets the computation of a progress indicator's remaining time.

If the remaining time was set manually, it reverts to its default state where it is computed automatically.
