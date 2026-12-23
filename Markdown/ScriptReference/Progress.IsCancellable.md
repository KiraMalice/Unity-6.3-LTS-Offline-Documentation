---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.IsCancellable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.IsCancellable.html"
source_sha256: 4ba02e8e816311f62a52dcd4e3ec2813d3d70d25ef312e6f119f079ceca9d93e
---

# [Progress](Progress.md).IsCancellable

## Declaration

```csharp
public static bool IsCancellable(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**bool**
True if you can cancel the task, false otherwise.

### Description

Indicates whether you can cancel the progress indicator's associated task.
