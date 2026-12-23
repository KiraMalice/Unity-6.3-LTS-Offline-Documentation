---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.InstantiateWithCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IndexedCollectionPropertyBag_2.InstantiateWithCount.html"
source_sha256: 6b2f3a0102a26b98d1eb10f6ca516e3e678f3953970a1fcfe23b59a5c73f95fe
---

# [IndexedCollectionPropertyBag<T0,T1>](Unity.Properties.IndexedCollectionPropertyBag_2.md).InstantiateWithCount

## Declaration

```csharp
protected TList InstantiateWithCount(int count);
```

### Description

Implement this method to provide custom type instantiation with a count value for the container type.

You MUST also override [InstantiationKind](Unity.Properties.InstantiationKind.md) to return `ConstructionType.PropertyBagOverride` for this method to be called.
