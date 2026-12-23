---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorCullingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorCullingMode.html"
source_sha256: ccb01c0356d83d3e7818fb4d8ff4ee13c214c555150e3f5812338f4718cfaedb
---

# AnimatorCullingMode

enumeration

## Declaration

```csharp

```

### Description

The culling mode for an Animator.

To specify how an Animator manages animations for objects that might not be visible, set a value from this enum to [Animator.cullingMode](Animator-cullingMode.md).

```csharp
using UnityEngine;

// This example demonstrates how to change the culling mode of an Animator component based on the distance between the
// object and the main camera. This can be useful to optimize performance by disabling animations when objects are far
// away from the camera.
[RequireComponent(typeof(Animator))]
public class AnimatorCullingModeExample : MonoBehaviour
{
    // The distance at which the Animator culling mode is set to CullCompletely.
    public float distanceToEnableCulling = 100.0f;

    Animator m_Animator;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
        m_Animator.cullingMode = AnimatorCullingMode.AlwaysAnimate;

        if (Camera.main == null)
        {
            Debug.LogError("There is no main camera in the scene.");
        }
    }

    void Update()
    {
        if (Camera.main == null)
        {
            return;
        }

        // Check the distance between the object and the camera.
        if (Vector3.Distance(transform.position, Camera.main.transform.position) < distanceToEnableCulling)
        {
            m_Animator.cullingMode = AnimatorCullingMode.AlwaysAnimate;
        }
        else
        {
            m_Animator.cullingMode = AnimatorCullingMode.CullCompletely;
        }
    }
}
```

Additional resources: [Animator.cullingMode](Animator-cullingMode.md).

### Properties

| Property | Description |
| --- | --- |
| [AlwaysAnimate](AnimatorCullingMode.AlwaysAnimate.md) | Always animate the entire character. Object is animated even when offscreen. |
| [CullUpdateTransforms](AnimatorCullingMode.CullUpdateTransforms.md) | Retarget, IK and write of Transforms are disabled when renderers are not visible. |
| [CullCompletely](AnimatorCullingMode.CullCompletely.md) | Animation is completely disabled when renderers are not visible. |
