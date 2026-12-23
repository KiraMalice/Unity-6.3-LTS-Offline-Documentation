---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IExcludeContravariantPropertyAdapter_1.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IExcludeContravariantPropertyAdapter_1.IsExcluded.html"
source_sha256: a0f0fa92049017d64f11c1cf8ee9fe293a0dc589bb1a212a2bd5ff3962838994
---

# [IExcludeContravariantPropertyAdapter<T0>](Unity.Properties.IExcludeContravariantPropertyAdapter_1.md).IsExcluded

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

Invoked when the visitor encounters any property.
