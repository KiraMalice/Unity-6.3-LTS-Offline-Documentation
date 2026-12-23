---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag_1.Instantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag_1.Instantiate.html"
source_sha256: eb7c38d49bc7ce38b591eb72afd0b5ffc0fbcf138d0cdf36c09aef8093e68be2
---

# [PropertyBag<T0>](Unity.Properties.PropertyBag_1.md).Instantiate

## Declaration

```csharp
protected TContainer Instantiate();
```

### Description

Implement this method to provide custom type instantiation for the container type.

You MUST also override [InstantiationKind](Unity.Properties.InstantiationKind.md) to return `ConstructionType.PropertyBagOverride` for this method to be called.
