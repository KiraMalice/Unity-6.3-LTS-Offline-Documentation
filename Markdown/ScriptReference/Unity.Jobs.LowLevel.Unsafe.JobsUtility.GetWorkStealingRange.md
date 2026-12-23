---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.GetWorkStealingRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.GetWorkStealingRange.html"
source_sha256: 9b00b52cc05b395c285af8f2150e8e133eb242589b21bde8eb68d67cd3c0e4af
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).GetWorkStealingRange

## Declaration

```csharp
public static bool GetWorkStealingRange(ref Unity.Jobs.LowLevel.Unsafe.JobRanges ranges,
int jobIndex,
out int beginIndex,
out int endIndex);
```

### Returns

**bool**
Returns true if successful.

### Description

Gets a work stealing range.
