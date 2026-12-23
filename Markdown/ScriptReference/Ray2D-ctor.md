---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray2D-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray2D-ctor.html"
source_sha256: 3405720e1c2518020709fb7b857a13a424508886c506fa72a57487458352bce6
---

# Ray2D Constructor

## Declaration

```csharp
public Ray2D(Vector2 origin,
Vector2 direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| Vector2 | Origin. |
| Vector2 | Direction. |

### Description

Creates a 2D ray starting at [origin](Ray2D-origin.md) along [direction](Ray2D-direction.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Create a ray from the transform position along the transform's z-axis
        Ray2D ray = new Ray2D(transform.position, transform.forward);
    }
}
```
