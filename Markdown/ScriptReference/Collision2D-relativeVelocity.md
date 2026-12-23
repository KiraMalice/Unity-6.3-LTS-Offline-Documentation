---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-relativeVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-relativeVelocity.html"
source_sha256: c5478f725f96a6a93a24199f0bd6162ff52b383cb0c8b7346be491b5ea27d89a
---

# [Collision2D](Collision2D.md).relativeVelocity

## Declaration

```csharp
public Vector2 relativeVelocity;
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

    void OnCollisionEnter2D(Collision2D collision)
    {
        if (collision.relativeVelocity.magnitude > 2)
            audioSource.Play();
    }
}
```
