---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-relativeVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-relativeVelocity.html"
source_sha256: 474aee7fd8f5d27ce66a48903f64c727ed4ba347a964873e590fcca17ebbbbde
---

# [Collision](Collision.md).relativeVelocity

## Declaration

```csharp
public Vector3 relativeVelocity;
```

### Description

The relative linear velocity of the two colliding objects (Read Only).

```csharp
// Play a sound when we hit an object with a big velocity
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
        if (collision.relativeVelocity.magnitude > 2)
            audioSource.Play();
    }
}
```
