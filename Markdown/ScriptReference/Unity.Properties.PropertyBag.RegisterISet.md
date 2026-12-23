---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.RegisterISet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.RegisterISet.html"
source_sha256: 96b4f8af47592de5fc5df6bc2e86a8218f8ee4b01ea2b316cc93e055339a6ec1
---

# [PropertyBag](Unity.Properties.PropertyBag.md).RegisterISet

## Declaration

```csharp
public static void RegisterISet();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified ISet\_1 type.

To generate AOT paths for visitors use [[RegisterISet{TContainer, TList, TElement}]] instead.

---

## Declaration

```csharp
public static void RegisterISet();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified ISet\_1 type.

The container is required to provide AOT code paths for [PropertyVisitor](Unity.Properties.PropertyVisitor.md).
