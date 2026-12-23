---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryState_1.GetEnumerator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryState_1.GetEnumerator.html"
source_sha256: b26fbb8356714d5ea113c8c89e138c1d276d85cd1d167530b47033b9ffee3227
---

# [UQueryState<T0>](UIElements.UQueryState_1.md).GetEnumerator

## Declaration

```csharp
public Enumerator<T> GetEnumerator();
```

### Returns

**Enumerator<T>**
A UQueryState\_1.Enumerator instance configured to traverse the results.

### Description

Allows traversing the results of the query with `foreach` without creating GC allocations.
