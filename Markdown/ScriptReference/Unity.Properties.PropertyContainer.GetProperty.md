---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.GetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.GetProperty.html"
source_sha256: 27fa7c51607e4d5e85710881a8d30e1e74aaee1c23376e618884c31a236845de
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).GetProperty

## Declaration

```csharp
public static Unity.Properties.IProperty GetProperty(TContainer container,
ref Unity.Properties.PropertyPath path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container tree to search. |
| path | The property path to resolve. |

### Returns

**IProperty**
The [IProperty](Unity.Properties.IProperty.md) for the given path.

### Description

Gets an [IProperty](Unity.Properties.IProperty.md) on the specified container for the given [PropertyPath](Unity.Properties.PropertyPath.md).

While the container data is not actually read from or written to. The container itself is needed to resolve polymorphic fields and list elements.
