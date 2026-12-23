---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IExcludePropertyAdapter_2.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IExcludePropertyAdapter_2.IsExcluded.html"
source_sha256: 1fe67b30f56bffce40621b40bb831abaa149b58d27b89cbebf3029f1e6e77d7c
---

# [IExcludePropertyAdapter<T0,T1>](Unity.Properties.IExcludePropertyAdapter_2.md).IsExcluded

## Declaration

```csharp
public bool IsExcluded(ExcludeContext<TContainer,TValue> context,
ref TContainer container,
ref TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context being visited. |
| container | The container being visited. |
| value | The value being visited. |

### Returns

**bool**
`true` if visitation should be skipped, `false` otherwise.

### Description

Invoked when the visitor encounters specific a `TContainer` and `TValue` pair.
