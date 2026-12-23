---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item-finished.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item-finished.html"
source_sha256: c12504d52bc7d9a8884624f0c8de2053be84c56e347d8a1f77881f65e7d87301
---

# [Progress.Item](Progress.Item.md).finished

## Declaration

```csharp
public bool finished;
```

### Description

Returns true if the progress indicator is finished, but not removed.

A progress indicator is considered finished when its status is either [Succeeded](Progress.Status.Succeeded.md) or [Failed](Progress.Status.Failed.md).  
  
Additional resources: [Progress.GetStatus](Progress.GetStatus.md), [Status](Progress.Status.md).
