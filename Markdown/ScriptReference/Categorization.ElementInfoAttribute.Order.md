---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Categorization.ElementInfoAttribute.Order.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Categorization.ElementInfoAttribute.Order.html"
source_sha256: 3e17dc0fd6271ea903a093a22687a0638158b543719b8563e1a67abf60e5ccfe
---

# [ElementInfoAttribute](Categorization.ElementInfoAttribute.md).Order

## Declaration

```csharp
public int Order;
```

### Description

The position this element should take in the parent category.

If elements with different Name are at same Order, they are sorted by their Name.  
  
If Order is not specified, int.MaxValue will be used.
