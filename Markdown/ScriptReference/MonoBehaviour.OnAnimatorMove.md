---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnAnimatorMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnAnimatorMove.html"
source_sha256: 6d4163db8d6b8b4002c7955cd74d181d40856ef9b2461f231b1f0a58562797d9
---

# [MonoBehaviour](MonoBehaviour.md).OnAnimatorMove()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Callback for processing animation movements for modifying root motion.

This callback will be invoked at each frame after the state machines and the animations have been evaluated,
but before [OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md).  
  
Additional resources: [Root motion](../Manual/RootMotion.md).

```csharp
// Attach this script to your character GameObject that has an Animator and optionally a Rigidbody.
// Enable "Apply Root Motion" on the Animator. Adjust rootMotionMultiplier to speed up or slow down root motion.

using UnityEngine;

[RequireComponent(typeof(Animator))]
public class RootMotionModifier : MonoBehaviour
{
    public float rootMotionMultiplier = 2.0f; // Scale the root motion

    private Animator animator;
    private Rigidbody rb;

    void Awake()
    {
        animator = GetComponent<Animator>();
        rb = GetComponent<Rigidbody>();
    }

    void OnAnimatorMove()
    {
        // Only modify root motion if we have a Rigidbody
        if (rb != null)
        {
            // Get the deltaPosition from the Animator
            Vector3 deltaPosition = animator.deltaPosition * rootMotionMultiplier;
            // Preserve vertical velocity (for example, gravity)
            Vector3 velocity = deltaPosition / Time.deltaTime;
            velocity.y = rb.velocity.y;
            rb.velocity = velocity;

            // Optionally apply root rotation
            rb.MoveRotation(rb.rotation * animator.deltaRotation);
        }
        else
        {
            // If no Rigidbody, just move the transform
            transform.position += animator.deltaPosition * rootMotionMultiplier;
            transform.rotation *= animator.deltaRotation;
        }
    }
}
```
