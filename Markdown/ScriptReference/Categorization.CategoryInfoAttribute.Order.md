---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Categorization.CategoryInfoAttribute.Order.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Categorization.CategoryInfoAttribute.Order.html"
source_sha256: 771f008b310f72a5403178ac743ca55fb04d0be8777001a8201c94d5a1c14d38
---

# [CategoryInfoAttribute](Categorization.CategoryInfoAttribute.md).Order

## Declaration

```csharp
public int Order;
```

### Description

The position this category should use.

If categories with different name are at same Order, they are sorted by their Name.  
  
If Order is not specified, int.MaxValue will be used.  
  
If several different order are provided through different attribute, first found will be used.
