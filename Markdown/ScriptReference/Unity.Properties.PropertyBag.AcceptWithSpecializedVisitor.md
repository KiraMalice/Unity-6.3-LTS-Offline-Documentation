---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.AcceptWithSpecializedVisitor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.AcceptWithSpecializedVisitor.html"
source_sha256: 478d5433ccf09fa0fabdeac6cccbf1eecbeeb6e55d7599ebea07d6616bdae153
---

# [PropertyBag](Unity.Properties.PropertyBag.md).AcceptWithSpecializedVisitor

## Declaration

```csharp
public static void AcceptWithSpecializedVisitor(IPropertyBag<TContainer> properties,
Unity.Properties.IPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The property bag to visit. |
| visitor | The visitor or specialized visitor to invoke. |
| container | The container being visited. |

### Description

Accepts visitation for the given property bag and tries to invoke the most specialized visitor first.
