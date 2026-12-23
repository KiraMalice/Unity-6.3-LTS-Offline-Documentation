---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.IObjectPool_1.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.IObjectPool_1.Clear.html"
source_sha256: de26a5eea58562665cbd5c56d3d7fc500df9266c76832fdb06162c7f0f7ec300
---

# [IObjectPool<T0>](Pool.IObjectPool_1.md).Clear

## Declaration

```csharp
public void Clear();
```

### Description

Removes all pooled items. If the pool contains a destroy callback then it will be called for each item that is in the pool.
