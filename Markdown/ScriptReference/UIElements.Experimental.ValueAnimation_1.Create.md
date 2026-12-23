---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.ValueAnimation_1.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.ValueAnimation_1.Create.html"
source_sha256: 679fb160859492bced05e408c2f05ca8245a85d17064c620a8099d28b93b3e4a
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ValueAnimation<T0>](UIElements.Experimental.ValueAnimation_1.md).Create

## Declaration

```csharp
public static ValueAnimation<T> Create(UIElements.VisualElement e,
Func<T,T,float,T> interpolator);
```

### Description

Creates a new ValueAnimation object or returns an available one from it's instance pool.
