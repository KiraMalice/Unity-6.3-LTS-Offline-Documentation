---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.OnCollisionEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.OnCollisionEnter.html"
source_sha256: d0e8426fea01af3addb9dd075a070a9d9acb3fd0faa40c51d55f386d4b03b6e1
---

# [Collider](Collider.md).OnCollisionEnter(Collision)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision data associated with this collision event. |

### Description

OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider.

In contrast to [OnTriggerEnter](Collider.OnTriggerEnter.md), [OnCollisionEnter](Collider.OnCollisionEnter.md) is passed the [Collision](Collision.md) class and not a Collider.
The [Collision](Collision.md) class contains information, for example, about contact points and impact velocity.
Notes: Collision events are only sent if one of the colliders also has a non-kinematic rigidbody attached. Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void OnCollisionEnter(Collision collision)
    {
        foreach (ContactPoint contact in collision.contacts)
        {
            Debug.DrawRay(contact.point, contact.normal, Color.white);
        }
        if (collision.relativeVelocity.magnitude > 2)
            audioSource.Play();
    }
}
```

Another example:

```csharp
// A grenade
// - instantiates an explosion Prefab when hitting a surface
// - then destroys itself

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject explosionPrefab;

    void OnCollisionEnter(Collision collision)
    {
        ContactPoint contact = collision.contacts[0];
        Quaternion rotation = Quaternion.FromToRotation(Vector3.up, contact.normal);
        Vector3 position = contact.point;
        Instantiate(explosionPrefab, position, rotation);
        Destroy(gameObject);
    }
}
```
