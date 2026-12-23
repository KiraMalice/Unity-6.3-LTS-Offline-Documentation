---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.Move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.Move.html"
source_sha256: 0860f8baf0bc21af8351f58668c549a10d629e63a91e5782e96df9f6f6e3715a
---

# [Rigidbody](Rigidbody.md).Move

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void Move(Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The new position for the Rigidbody. |
| rotation | The new rotation for the Rigidbody. |

### Description

Moves the Rigidbody to `position` and rotates the Rigidbody to `rotation`.

Use [Rigidbody.Move](Rigidbody.Move.md) to move and rotate a [Rigidbody](Rigidbody.md), complying with the Rigidbody's interpolation setting.  
  
If you enable Rigidbody interpolation on the [Rigidbody](Rigidbody.md), calling [Rigidbody.Move](Rigidbody.Move.md) results in a smooth transition between the two positions and rotations in any intermediate frames that Unity renders. Use [Rigidbody.Move](Rigidbody.Move.md) if you want to continuously move and rotate a Rigidbody in each [FixedUpdate](PlayerLoop.FixedUpdate.md).  
  
To teleport a Rigidbody from one position and rotation to another position and rotation, without Unity rendering intermediate positions, set [Rigidbody.position](Rigidbody-position.md) and [Rigidbody.rotation](Rigidbody-rotation.md) instead.
