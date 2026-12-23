---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.IsExcluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.IsExcluded.html"
source_sha256: 0647e0d1100151b07c69caa82cffd358ec7a01d560765abc48f4d5085103cda0
---

# [PropertyVisitor](Unity.Properties.PropertyVisitor.md).IsExcluded

## Declaration

```csharp
protected bool IsExcluded(Property<TContainer,TValue> property,
ref TContainer container,
ref TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property providing access to the data. |
| container | The container being visited. |
| value | The value being visited. |

### Returns

**bool**
`true` if the property should be skipped; otherwise, `false`.

### Description

Called before visiting each property to determine if the property should be visited.

This method is called after all IExcludePropertyAdapter\_1 have had a chance to run.
