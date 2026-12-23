---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.GetThreadedBatchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.GetThreadedBatchContext.html"
source_sha256: 956f3a35072b2092c6cc0e9e56c2b468f999d684045bf5f11bca7d8131e63fd4
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).GetThreadedBatchContext

## Declaration

```csharp
public Rendering.ThreadedBatchContext GetThreadedBatchContext();
```

### Returns

**ThreadedBatchContext**
Thread-safe and Burst-safe context.

### Description

Get the thread-safe API for interacting with a [BatchRendererGroup](Rendering.BatchRendererGroup.md) from Burst jobs.
