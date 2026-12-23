---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.CheckSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.CheckSphere.html"
source_sha256: efde0c7cc360551a4d3d25555cc60bdd6c49bea1bc4a2cd60eaf3cec71d0b689
---

# [Physics](Physics.md).CheckSphere

## Declaration

```csharp
public static bool CheckSphere(Vector3 position,
float radius,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Center of the sphere. |
| radius | Radius of the sphere. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Description

Returns true if there are any colliders overlapping the sphere defined by `position` and `radius` in world coordinates.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float sphereRadius;
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void WarningNoise()
    {
        // Play a noise if an object is within the sphere's radius.
        if (Physics.CheckSphere(transform.position, sphereRadius))
        {
            audioSource.Play();
        }
    }
}
```
