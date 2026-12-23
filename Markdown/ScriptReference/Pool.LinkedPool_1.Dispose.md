---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.LinkedPool_1.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.LinkedPool_1.Dispose.html"
source_sha256: dea5bd717583670ffbb90ce57f40abcde6fae9832be6f39ac98884870ffddd39
---

# [LinkedPool<T0>](Pool.LinkedPool_1.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Removes all pooled items. If the pool contains a destroy callback then it will be called for each item that is in the pool.
