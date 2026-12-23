---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.SweepTestAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.SweepTestAll.html"
source_sha256: c55b903df3051a0ea94c1b78c99f0672f1f7739837ffcbcc4f056f8a2c0ad7c4
---

# [Rigidbody](Rigidbody.md).SweepTestAll

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public RaycastHit[] SweepTestAll(Vector3 direction,
float maxDistance = Mathf.Infinity,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | The direction into which to sweep the rigidbody. |
| maxDistance | The length of the sweep. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**RaycastHit[]**
An array of all colliders hit in the sweep.

### Description

Like [Rigidbody.SweepTest](Rigidbody.SweepTest.md), but returns all hits.

The sweep may return multiple hits against the same collider if more then one of the rigidbody's attached colliders would hit it.  
  
Note that this function only works when a primitive collider type (sphere, cube or capsule) or a convex mesh is attached to the rigidbody object - concave mesh colliders will not work, although they can be detected in the Scene by the sweep.  
  
This function can only return up to 128 hits.
