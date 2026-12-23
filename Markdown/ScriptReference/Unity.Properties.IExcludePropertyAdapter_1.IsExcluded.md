---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IExcludePropertyAdapter_1.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IExcludePropertyAdapter_1.IsExcluded.html"
source_sha256: 088781ce7536b42399926ed47bb8107f23de0370dd382bdd34ea0069206e76fb
---

# [IExcludePropertyAdapter<T0>](Unity.Properties.IExcludePropertyAdapter_1.md).IsExcluded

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

Invoked when the visitor encounters specific a `TValue`.
