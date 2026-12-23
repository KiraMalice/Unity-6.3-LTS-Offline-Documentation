---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-rigidbody.html"
source_sha256: e735abcdcb1ddec14b121c079ef0e6fe1afe1969f091cc0abc8cf3b4c6d49324
---

# [Collision2D](Collision2D.md).rigidbody

## Declaration

```csharp
public Rigidbody2D rigidbody;
```

### Description

The incoming [Rigidbody2D](Rigidbody2D.md) involved in the collision with the [otherRigidbody](Collision2D-otherRigidbody.md).

This may be null if the [Collision2D.collider](Collision2D-collider.md) is not attached to a [Rigidbody2D](Rigidbody2D.md).  
  
Additional resources: [Collider2D](Collider2D.md) and [Rigidbody2D](Rigidbody2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnCollisionEnter2D(Collision2D collision2D)
    {
        //If the object we collided with was a Runner and not a Catcher.
        if (collision2D.transform.name == "Runner")
        {
            StartCoroutine(StuckInTheMud(collision2D));
        }
    }

    //Freeze the object in position for 5 seconds
    public IEnumerator StuckInTheMud(Collision2D victim)
    {
        victim.rigidbody.bodyType = RigidbodyType2D.Kinematic;
        yield return new WaitForSeconds(5f);
        victim.rigidbody.bodyType = RigidbodyType2D.Dynamic;
    }
}
```
