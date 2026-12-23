---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.RegisterIList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.RegisterIList.html"
source_sha256: 28017cb3ac6aa5df7a0cceceb7003c3ff54fe557fe6c91f5f597a4dbcf43123c
---

# [PropertyBag](Unity.Properties.PropertyBag.md).RegisterIList

## Declaration

```csharp
public static void RegisterIList();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified IList\_1 type.

To generate AOT paths for visitors use [[RegisterIList{TContainer, TList, TElement}]] instead.

---

## Declaration

```csharp
public static void RegisterIList();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified IList\_1 type.

The container is required to provide AOT code paths for [PropertyVisitor](Unity.Properties.PropertyVisitor.md).
