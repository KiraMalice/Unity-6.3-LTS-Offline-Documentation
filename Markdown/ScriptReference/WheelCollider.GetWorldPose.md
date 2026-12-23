---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider.GetWorldPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider.GetWorldPose.html"
source_sha256: a164785edfd4d4fd766585697cf0abbc07f9bd68ff31dd4c63a37c143a5c239c
---

# [WheelCollider](WheelCollider.md).GetWorldPose

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public void GetWorldPose(out Vector3 pos,
out Quaternion quat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pos | Position of the wheel in world space. |
| quat | Rotation of the wheel in world space. |

### Description

Gets the world space pose of the wheel accounting for ground contact, suspension limits, steer angle, and rotation angle (angles in degrees).
