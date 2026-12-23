---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointDrive-positionSpring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointDrive-positionSpring.html"
source_sha256: 0839b23c51b25593c442ec701b47812eb3bd3597f300cb35a754c541fedf3179
---

# [JointDrive](JointDrive.md).positionSpring

## Declaration

```csharp
public float positionSpring;
```

### Description

Strength of a rubber-band pull toward the defined direction. Only used if `mode` includes Position.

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
