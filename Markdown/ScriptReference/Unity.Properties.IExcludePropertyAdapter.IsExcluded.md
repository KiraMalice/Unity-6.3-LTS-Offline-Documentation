---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IExcludePropertyAdapter.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IExcludePropertyAdapter.IsExcluded.html"
source_sha256: 0c42a3dbdf439233c6e18d7ee1115e79950b8df1b73ab282da9aac192cf54dae
---

# [IExcludePropertyAdapter](Unity.Properties.IExcludePropertyAdapter.md).IsExcluded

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

Invoked when the visitor encounters any property.
