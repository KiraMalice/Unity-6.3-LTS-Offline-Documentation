---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item-progress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item-progress.html"
source_sha256: 8958edc0f87ff8068c56b8eed0bd198c2f30b11c65fe514752ea339eda1d40b6
---

# [Progress.Item](Progress.Item.md).progress

## Declaration

```csharp
public float progress;
```

### Description

Returns the progress value of a progress indicator's associated task.

While the associated event is in progress, this value is usually between 0 and 1. If it is -1, progress is indefinite.
If it is -2, progress has not been reported yet.  
  
Additional resources: [Progress.Item.Report](Progress.Item.Report.md).
