---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.TryGetPropertyBagForValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.TryGetPropertyBagForValue.html"
source_sha256: 5a991106b5839d80ff226550c7d3628bf2f28fcf9bec3358176c641344dd2968
---

# [PropertyBag](Unity.Properties.PropertyBag.md).TryGetPropertyBagForValue

## Declaration

```csharp
public static bool TryGetPropertyBagForValue(ref TValue value,
out Unity.Properties.IPropertyBag propertyBag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value type to retrieve a property bag for. |
| propertyBag | When this method returns, contains the property bag associated with the specified value, if the bag is found; otherwise, null. |

### Returns

**bool**
`true` if the property bag was found for the specified value; otherwise, `false`.

### Description

Gets a property bag for the concrete type of the given value.
