---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.TeleportRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.TeleportRoot.html"
source_sha256: f3d955ca05093889c91736ee41d7cd9a41f2ccc64bf78e3b74bcd45060b9b0d6
---

# [ArticulationBody](ArticulationBody.md).TeleportRoot

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void TeleportRoot(Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The new position of the root articulation body. |
| rotation | The new orientation of the root articulation body. |

### Description

Teleport the root body of the articulation to a new pose.

Articulations are immutable once created, so it's not possible to change positions, orientations or velocities of the articulation bodies. However, you can still move the root body of the articulation with this function. To do so, call the function with the root body of the articulation. Assign zero vectors to [ArticulationBody.linearVelocity](ArticulationBody-linearVelocity.md) and [ArticulationBody.angularVelocity](ArticulationBody-angularVelocity.md) of the root articulation to reset the movement after [ArticulationBody.TeleportRoot](ArticulationBody.TeleportRoot.md).
