---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-defaultContactOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-defaultContactOffset.html"
source_sha256: 8427bdfab0029d3dffd778b2a08b996c67e076594d0986c63ebf77d9282e93e9
---

# [Physics](Physics.md).defaultContactOffset

## Declaration

```csharp
public static float defaultContactOffset;
```

### Description

The default contact offset of the newly created colliders.

Colliders whose distance is less than the sum of their contactOffset values will generate contacts. The contact offset must be positive. Contact offset allows the collision detection system to predictively enforce the contact constraint even when the objects are slightly separated.
