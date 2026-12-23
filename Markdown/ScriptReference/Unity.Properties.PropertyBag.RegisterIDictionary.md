---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.RegisterIDictionary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.RegisterIDictionary.html"
source_sha256: 4684c7da17375a49ef809147d39437c66f06fb92bafaea9f3d008ba91abb9631
---

# [PropertyBag](Unity.Properties.PropertyBag.md).RegisterIDictionary

## Declaration

```csharp
public static void RegisterIDictionary();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified IDictionary\_2 type.

To generate AOT paths for visitors use [[RegisterIDictionary{TContainer, TDictionary, TKey, TValue}]] instead.

---

## Declaration

```csharp
public static void RegisterIDictionary();
```

### Description

Creates and registers a IPropertyBag\_1 for the specified IDictionary\_2 type.

The container is required to provide AOT code paths for [PropertyVisitor](Unity.Properties.PropertyVisitor.md).
