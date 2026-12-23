---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-contacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-contacts.html"
source_sha256: b533bdab6e885d671501d17dac6043411323e532536f3b45ccbb6bb46363fec3
---

# [Collision2D](Collision2D.md).contacts

## Declaration

```csharp
public ContactPoint2D[] contacts;
```

### Description

The specific points of contact with the incoming Collider2D. You should avoid using this as it produces memory garbage. Use [GetContact](Collision2D.GetContact.md) or [GetContacts](Collision2D.GetContacts.md) instead.

Additional resources: [Collider2D](Collider2D.md) class.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject explosion;

    void OnCollisionEnter2D(Collision2D coll)
    {
        // If a missile hits this object
        if (coll.transform.tag == "Missile")
        {
            Debug.Log("HIT!");

            // Spawn an explosion at each point of contact
            foreach (ContactPoint2D missileHit in coll.contacts)
            {
                Vector2 hitPoint = missileHit.point;
                Instantiate(explosion, new Vector3(hitPoint.x, hitPoint.y, 0), Quaternion.identity);
            }
        }
    }
}
```
