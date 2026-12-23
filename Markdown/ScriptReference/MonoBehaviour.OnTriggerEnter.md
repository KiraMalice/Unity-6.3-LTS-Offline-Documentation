---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTriggerEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTriggerEnter.html"
source_sha256: a7f79344f911ef2ee7466cc652cb6ae183e2e2e147e612708877a89d65dc36e7
---

# [MonoBehaviour](MonoBehaviour.md).OnTriggerEnter(Collider)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other [Collider](Collider.md) involved in this collision. |

### Description

Called when a collider enters a trigger collider.

`OnTriggerEnter` is called on whichever iteration of the physics `FixedUpdate` loop Unity first detects that the collider has entered the trigger. The colliders involved are not always at the point of initial contact when Unity detects the collision.  
  
Both GameObjects must contain a [Collider](Collider.md) component. At least one of the colliders must be a trigger collider and at least one must be a physics body collider. For more information, refer to [OnTrigger events](../Manual/collider-interactions-ontrigger.md).  
  
Both the trigger and the collider that touches the trigger receive `OnTriggerEnter` if they have implemented it. Trigger events are sent to disabled MonoBehaviours to allow enabling Behaviours in response to collisions.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    private float speed = 2f;

    //Moves this GameObject 2 units a second in the forward direction
    void Update()
    {
        transform.Translate(Vector3.forward * Time.deltaTime * speed);
    }

    //Upon collision with another GameObject, this GameObject will reverse direction
    private void OnTriggerEnter(Collider other)
    {
        speed = speed * -1;
    }
}
```
