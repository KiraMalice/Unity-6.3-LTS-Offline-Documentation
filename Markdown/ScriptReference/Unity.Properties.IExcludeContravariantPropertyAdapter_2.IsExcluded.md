---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IExcludeContravariantPropertyAdapter_2.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IExcludeContravariantPropertyAdapter_2.IsExcluded.html"
source_sha256: 525f5d918d4e7d2da472256e9bc259bfe44d244d5fc0ad130f07db7d7e3b0d71
---

# [IExcludeContravariantPropertyAdapter<T0,T1>](Unity.Properties.IExcludeContravariantPropertyAdapter_2.md).IsExcluded

## Declaration

```csharp
public bool IsExcluded(ExcludeContext<TContainer> context,
ref TContainer container,
TValue value);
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
