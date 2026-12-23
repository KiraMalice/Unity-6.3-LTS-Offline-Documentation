---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointDrive-positionDamper.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointDrive-positionDamper.html"
source_sha256: 509c158916d1d239218f7d66aef388dfc5c9fca31f1ecaa425d7c6fe6a87ed41
---

# [JointDrive](JointDrive.md).positionDamper

## Declaration

```csharp
public float positionDamper;
```

### Description

Resistance strength against the Position Spring. Only used if `mode` includes Position.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Create a JointDrive, configure it, and assign it to the zDrive of a ConfigurableJoint.
    void Start()
    {
        ConfigurableJoint joint = gameObject.AddComponent<ConfigurableJoint>();
        joint.targetPosition = new Vector3(0, 0, -10);

        JointDrive drive = new JointDrive
        {
            positionSpring = 50,         // Add a spring force to pull toward the target position
            positionDamper = 10,         // Dampen oscillations
            maximumForce = Mathf.Infinity // Allow unlimited force
        };

        joint.zDrive = drive; // Assign the configured drive to the zDrive of the joint
    }
}
```
