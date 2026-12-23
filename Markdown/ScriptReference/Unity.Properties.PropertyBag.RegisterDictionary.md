---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.RegisterDictionary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.RegisterDictionary.html"
source_sha256: 2a000b2e74d7b9357941eccefb920ad840c8aae0a6ef7417c16f1db8d15deb17
---

# [PropertyBag](Unity.Properties.PropertyBag.md).RegisterDictionary

## Declaration

```csharp
public static void RegisterDictionary();
```

### Description

Creates and registers a IPropertyBag\_1 for a Dictionary\_2 type.

To generate AOT paths for visitors use [[RegisterDictionary{TContainer, TKey, TValue}]] instead.

---

## Declaration

```csharp
public static void RegisterDictionary();
```

### Description

Creates and registers a IPropertyBag\_1 for a Dictionary\_2 type.

The container is required to provide AOT code paths for [PropertyVisitor](Unity.Properties.PropertyVisitor.md).
