---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.IgnoreLayerCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.IgnoreLayerCollision.html"
source_sha256: d6babff8331fc77cf76648b03364d88d0ace280181130aa495287f8009c925b8
---

# [Physics2D](Physics2D.md).IgnoreLayerCollision

## Declaration

```csharp
public static void IgnoreLayerCollision(int layer1,
int layer2,
bool ignore);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer1 | ID of the first layer. |
| layer2 | ID of the second layer. |
| ignore | Should collisions between these layers be ignored? |

### Description

Choose whether to detect or ignore collisions between a specified pair of layers.

Additional resources: [GetIgnoreLayerCollision](Physics2D.GetIgnoreLayerCollision.md).
