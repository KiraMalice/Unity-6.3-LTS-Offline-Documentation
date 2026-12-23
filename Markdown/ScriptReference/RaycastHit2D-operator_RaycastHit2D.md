---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D-operator_RaycastHit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D-operator_RaycastHit2D.html"
source_sha256: d596d84270ae9cd16333a35e9f7280cab9e7b3950e9514cd311779c3fbb1e812
---

# [RaycastHit2D](RaycastHit2D.md).bool

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| hit | The RaycastHit2D to being checked for valid results. |

### Description

Implicit operator used to return a `true` or `false` result indicating if the result is valid or not.

When using any physics query that returns a RaycastHit2D, you should always first check to see if it contains a valid result which indicates a hit (intersection) was detected. You can do this by checking if the RaycastHit2D is `true` or `false`.  
  
**NOTE:** A valid result is indicated by the field RaycastHit2D.Collider referring to a valid [Collider2D](Collider2D.md) i.e. not being NULL. This operator is therefore equivalent to checking if that field is NULL ( `false` ) or not NULL ( `true` ).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Vector2 direction;

    void Update()
    {
        // Cast a ray in the direction specified in the inspector.
        RaycastHit2D hit = Physics2D.Raycast(transform.position, direction);

        // If something was hit, draw a line from the start position to the point we intersected.
        if (hit)
            Debug.DrawLine(transform.position, hit.point, Color.yellow);
    }
}
```
