---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnJointBreak2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnJointBreak2D.html"
source_sha256: 81d3fbd3d357ed2ba12f8ef48196e735701a81b97faf21b8c833fa280c53ce24
---

# [MonoBehaviour](MonoBehaviour.md).OnJointBreak2D(Joint2D)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when a [Joint2D](Joint2D.md) attached to the same game object breaks.

When the [Joint2D.reactionForce](Joint2D-reactionForce.md) is higher than the [Joint2D.breakForce](Joint2D-breakForce.md) or the [Joint2D.reactionTorque](Joint2D-reactionTorque.md) is higher than the [Joint2D.breakTorque](Joint2D-breakTorque.md) of the joint, the joint will break.
When the joint breaks, [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) will be called and the specific [Joint2D](Joint2D.md) that broke will be passed in.  
  
After [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) is called, the joint action depends on the option selected in [Joint2D.breakAction](Joint2D-breakAction.md).  
  
Additional resources: [Joint2D.breakForce](Joint2D-breakForce.md), [Joint2D.breakTorque](Joint2D-breakTorque.md), [Joint2D.reactionForce](Joint2D-reactionForce.md) and [Joint2D.reactionTorque](Joint2D-reactionTorque.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnJointBreak2D(Joint2D brokenJoint)
    {
        Debug.Log("A joint has just been broken!");
        Debug.Log("The broken joint exerted a reaction force of " + brokenJoint.reactionForce);
        Debug.Log("The broken joint exerted a reaction torque of " + brokenJoint.reactionTorque);
    }
}
```
