---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetCountPerStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetCountPerStatus.html"
source_sha256: 9835d1da54b07ca45db87a56891c709f7633f1b5b84b7f7abcf58a96331deb1b
---

# [Progress](Progress.md).GetCountPerStatus

## Declaration

```csharp
public static int[] GetCountPerStatus();
```

### Returns

**int[]**
An array that contains the count of progress indicators per status. Each index maps a single status from the [Status](Progress.Status.md) enum.

### Description

For each available status, gets the number of progress indicators with that status.
