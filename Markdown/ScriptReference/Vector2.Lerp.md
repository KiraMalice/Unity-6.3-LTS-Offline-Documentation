---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Lerp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Lerp.html"
source_sha256: 00960ed0f24366cf6880d730fa39486d840aadd9c7641097bee3317f8995b16f
---

# [Vector2](Vector2.md).Lerp

## Declaration

```csharp
public static Vector2 Lerp(Vector2 a,
Vector2 b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to interpolate between. |
| b | The second vector to interpolate between. |
| t | The amount to interpolate between. |

### Returns

**Vector2**
When `t` is equal to 0, returns `a`. When `t` is equal to 1, returns `b`. When `t` is equal to 0.5, returns the midpoint of `a` and `b`.

### Description

Linearly interpolates between vectors `a` and `b` by `t`.

The parameter `t` is clamped to the range [0, 1].  
  
When `t` = 0 returns `a`.   
When `t` = 1 return `b`.   
When `t` = 0.5 returns the midpoint of `a` and `b`.  
  
Additional resources: [LerpUnclamped](Vector2.LerpUnclamped.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Vector2 destination;

    void Update()
    {
        //Moves the GameObject from it's current position to destination over time
        transform.position = Vector2.Lerp(transform.position, destination, Time.deltaTime);
    }
}
```
