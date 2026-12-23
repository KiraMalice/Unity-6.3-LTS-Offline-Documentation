---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BoundProperty-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BoundProperty-version.html"
source_sha256: 56a754310de549d465a8129321e6c3be410dc57ba346409b75b037d3f9fd6918
---

# [BoundProperty](Animations.BoundProperty.md).version

## Declaration

```csharp
public int version;
```

### Description

The version of the BoundProperty.

Use this property to determine whether the BoundProperty object identifies an existing bound property.  
  
During the life of an application, its Version can overflow and wrap around. For this reason, you cannot assume that a BoundProperty with a higher Version is more recent than a BoundProperty with a lower Version. The lower Version could be more recent.
