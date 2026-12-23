---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.SmoothDamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.SmoothDamp.html"
source_sha256: 3cc64842a088478ea8cba62ac869423605a42bfff64b60517805ea8da5bf079c
---

# [Vector2](Vector2.md).SmoothDamp

## Declaration

```csharp
public static Vector2 SmoothDamp(Vector2 current,
Vector2 target,
ref Vector2 currentVelocity,
float smoothTime,
float maxSpeed = Mathf.Infinity,
float deltaTime = Time.deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| current | The current position. |
| target | The position we are trying to reach. |
| currentVelocity | The current velocity, this value is modified by the function every time you call it. |
| smoothTime | Approximately the time it will take to reach the target. A smaller value will reach the target faster. |
| maxSpeed | Optionally allows you to clamp the maximum speed. |
| deltaTime | The time since the last call to this function. By default Time.deltaTime. |

### Returns

**Vector2**
The new position, moved part of the way from `current` towards `target`.

### Description

Gradually changes a vector towards a desired goal over time.

The vector is smoothed by some spring-damper like function, which will never overshoot.

```csharp
// Smooth towards the target

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform target;
    public float smoothTime = 0.3F;
    private Vector2 velocity = Vector2.zero;

    void Update()
    {
        // Define a target position above the target transform
        Vector2 targetPosition = target.TransformPoint(new Vector2(0, 5));

        // Smoothly move the camera towards that target position
        transform.position = Vector2.SmoothDamp(transform.position, targetPosition, ref velocity, smoothTime);
    }
}
```
