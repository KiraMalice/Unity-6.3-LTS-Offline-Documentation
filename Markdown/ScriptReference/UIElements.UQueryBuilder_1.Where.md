---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.Where.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.Where.html"
source_sha256: f25e5d155e23edca7767c0f730a5bace9d4fd1de7a4a24a3b44d8f29c7c4a63d
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).Where

## Declaration

```csharp
public UQueryBuilder<T> Where(Func<T,bool> selectorPredicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selectorPredicate | Predicate that must return true for selected elements. |

### Returns

**UQueryBuilder<T>**
QueryBuilder configured with the associated selection rules.

### Description

Selects all elements satifying the predicate.
