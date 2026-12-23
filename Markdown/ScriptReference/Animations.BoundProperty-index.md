---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BoundProperty-index.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BoundProperty-index.html"
source_sha256: 53ca5e0b7bb9b0f2afe222b5cdc1072db6429fa4147a12597b65417ba196db00
---

# [BoundProperty](Animations.BoundProperty.md).index

## Declaration

```csharp
public int index;
```

### Description

The index of this BoundProperty to the internal list of bound properties.

The bound property index is recycled when a domain reload occurs or when either the GameObject or Component associated with a BoundProperty is destroyed. When the index is recycled, the system increments the version identifier.
To represent the same BoundProperty, the Index and the Version must match. If the Index and Version differ, then the Index has been recycled.
