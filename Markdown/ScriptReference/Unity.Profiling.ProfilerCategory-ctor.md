---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerCategory-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerCategory-ctor.html"
source_sha256: e4cca7cd052c9efec22339d13db6ff0ea0b72a9f5dfaec0ec96ba0e1269c70cb
---

# ProfilerCategory Constructor

## Declaration

```csharp
public ProfilerCategory(string categoryName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| categoryName | Profiler category name. |

### Description

Use to construct ProfilerCategory by category name.

This constructor performs a lookup across built-in Profiler categories and stores the category identifier.
If the category does not exist, then it uses [ProfilerCategory.Scripts](Unity.Profiling.ProfilerCategory.Scripts.md) instead.
