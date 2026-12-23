---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnCollisionEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnCollisionEnter.html"
source_sha256: 45c0dbd325ae3866b072950468a897104f079923a31444c25646225d808b4191
---

# [MonoBehaviour](MonoBehaviour.md).OnCollisionEnter(Collision)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| collision | The [Collision](Collision.md) data associated with this collision. |

### Description

OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider.

`OnCollisionEnter` receives an instance of the [Collision](Collision.md) class as the `collision` parameter. This parameter contains information about the collision such as contact points and impact velocity. If you don't use this collision data in your `OnCollisionEnter` callback, leave out the `collision` parameter from the method declaration to avoid unneccessary calculations.  
  
**Note:** Collision events are only sent if one of the colliders also has a non-kinematic rigidbody attached. Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
`OnCollisionEnter` can be a [coroutine](../Manual/Coroutines.md)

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
