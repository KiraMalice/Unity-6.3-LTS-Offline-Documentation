---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.LinkedPool_1.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.LinkedPool_1.Clear.html"
source_sha256: 94513cd1c3e860e8caf522bb046dae47785fe7458433851b353780a8b827ad45
---

# [LinkedPool<T0>](Pool.LinkedPool_1.md).Clear

## Declaration

```csharp
public void Clear();
```

### Description

Removes all pooled items. If the pool contains a destroy callback then it will be called for each item that is in the pool.
