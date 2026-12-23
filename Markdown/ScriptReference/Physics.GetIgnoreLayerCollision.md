---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.GetIgnoreLayerCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.GetIgnoreLayerCollision.html"
source_sha256: 3af3efda6afdcebf4d22e472d560499da85a4d9f33ab208dd942dbc26c66c5a3
---

# [Physics](Physics.md).GetIgnoreLayerCollision

## Declaration

```csharp
public static bool GetIgnoreLayerCollision(int layer1,
int layer2);
```

### Description

Are collisions between `layer1` and `layer2` being ignored?

Returns the value set by [Physics.IgnoreLayerCollision](Physics.IgnoreLayerCollision.md) or in the Physics inspector.
