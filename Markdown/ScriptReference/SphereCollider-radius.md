---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SphereCollider-radius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SphereCollider-radius.html"
source_sha256: e23bdeea9c0325e96fc654bf0782e718a96bb5f7a459abdfc7c84eef3590de7b
---

# [SphereCollider](SphereCollider.md).radius

[Switch to Manual](../Manual/class-SphereCollider.md "Go to SphereCollider Component in the Manual")

## Declaration

```csharp
public float radius;
```

### Description

The radius of the sphere measured in the object's local space.

The sphere radius will be scaled by the transform's scale.

```csharp
using UnityEngine;

//Always attach a SphereCollider component to your GameObject
public class Example : MonoBehaviour
{
    //This declares your SphereCollider
    SphereCollider myCollider;

    void Start()
    {
        //Assigns the attached SphereCollider to myCollider
        myCollider = GetComponent<SphereCollider>();
    }

    void OnTriggerEnter(Collider other)
    {
        //This increases the Collider radius when the GameObject collides with a trigger Collider
        myCollider.radius += 2f;
    }
}
```
