---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointDrive-maximumForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointDrive-maximumForce.html"
source_sha256: f0b54c8ce40fda6912e96e79649417836e29e36f7a714e4db995e42706893538
---

# [JointDrive](JointDrive.md).maximumForce

## Declaration

```csharp
public float maximumForce;
```

### Description

Amount of force applied to push the object toward the defined direction.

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
