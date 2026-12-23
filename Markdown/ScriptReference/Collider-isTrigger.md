---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-isTrigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-isTrigger.html"
source_sha256: 66f022e9bc32d506a9358bfb0a058f1a0cb3512b61e9d739c8b91a12b2363099
---

# [Collider](Collider.md).isTrigger

## Declaration

```csharp
public bool isTrigger;
```

### Description

Specify if this collider is configured as a trigger.

A trigger doesn't register a collision with an incoming [Rigidbody](Rigidbody.md). Instead, it sends [OnTriggerEnter](Collider.OnTriggerEnter.md), [OnTriggerExit](Collider.OnTriggerExit.md) and [OnTriggerStay](Collider.OnTriggerStay.md) message
when a rigidbody enters or exits the trigger volume.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Collider m_ObjectCollider;

    void Start()
    {
        //Fetch the GameObject's Collider (make sure they have a Collider component)
        m_ObjectCollider = GetComponent<Collider>();
        //Here the GameObject's Collider is not a trigger
        m_ObjectCollider.isTrigger = false;
        //Output whether the Collider is a trigger type Collider or not
        Debug.Log("Trigger On : " + m_ObjectCollider.isTrigger);
    }

    void OnMouseDown()
    {
        //GameObject's Collider is now a trigger Collider when the GameObject is clicked. It now acts as a trigger
        m_ObjectCollider.isTrigger = true;
        //Output to console the GameObject’s trigger state
        Debug.Log("Trigger On : " + m_ObjectCollider.isTrigger);
    }
}
```
