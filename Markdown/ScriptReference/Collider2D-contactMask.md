---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-contactMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-contactMask.html"
source_sha256: 3c1b4cc3399e5d7861d8bf331e3201778cb6e3c122b98bea4be0693d17019a9b
---

# [Collider2D](Collider2D.md).contactMask

## Declaration

```csharp
public LayerMask contactMask;
```

### Description

Calculates the effective [LayerMask](LayerMask.md) that the [Collider2D](Collider2D.md) will use when determining if it can contact another [Collider2D](Collider2D.md).

The returned mask is calculated using a combination of the layer collision matrix and both the [Rigidbody2D](Rigidbody2D.md) and [Collider2D](Collider2D.md) layer overrides.; more detail is provided in the code example below:  
  
Additional resources: [Collider2D.CanContact](Collider2D.CanContact.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
         var myCollider = GetComponent<Collider2D>();
 
         Debug.Log(myCollider.contactMask);
         Debug.Log(CalculateContactMask(myCollider));
    }

    LayerMask CalculateContactMask(Collider2D collider)
    {
        Rigidbody2D body = collider.attachedRigidbody;

        LayerMask layerCollisionMask = Physics2D.GetLayerCollisionMask(collider.gameObject.layer);
        LayerMask includeMask = collider.includeLayers | (body ? body.includeLayers : new LayerMask());
        LayerMask excludeMask = collider.excludeLayers | (body ? body.excludeLayers : new LayerMask());

        return (layerCollisionMask | includeMask) & ~excludeMask;
    }
}
```
