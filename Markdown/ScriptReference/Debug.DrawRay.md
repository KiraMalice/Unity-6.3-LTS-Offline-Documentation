---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.DrawRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.DrawRay.html"
source_sha256: acf2ecbcced72a3a24c3ff90bf0083e39a6b6b21b7755185078d8c93d422230a
---

# [Debug](Debug.md).DrawRay

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void DrawRay(Vector3 start,
Vector3 dir,
Color color = Color.white,
float duration = 0.0f,
bool depthTest = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | Point in world space where the ray should start. |
| dir | Direction and length of the ray. |
| color | Color of the drawn line. |
| duration | How long the line will be visible for (in seconds). |
| depthTest | Determines whether objects closer to the camera obscure the line. |

### Description

Draws a line from `start` to `start` + `dir` in world coordinates.

The `duration` parameter determines how long the line will be visible after the frame it is drawn. If duration is 0 (the default) then the line is rendered 1 frame.  
  
If `depthTest` is set to true then the line will be obscured by other objects in the Scene that are nearer to the camera.  
  
The line will be drawn in the Scene view of the editor. If gizmo drawing is enabled in the game view, the line will also be drawn there.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Frame update example: Draws a 10 meter long green line from the position for 1 frame.
    void Update()
    {
        Vector3 forward = transform.TransformDirection(Vector3.forward) * 10;
        Debug.DrawRay(transform.position, forward, Color.green);
    }
}
```

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Event callback example: Debug-draw all contact points and normals for 2 seconds.
    void OnCollisionEnter(Collision collision)
    {
        Debug.DrawRay(collision.contacts[0].point, collision.contacts[0].normal, Color.green, 2, false);
    }
}
```
