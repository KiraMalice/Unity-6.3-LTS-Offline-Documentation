---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.CapsuleGeometry-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.CapsuleGeometry-ctor.html"
source_sha256: e1d4608ee88755305f880f01e2f92a5f95d8f6c354e22203a552bc466cf934a5
---

# CapsuleGeometry Constructor

## Declaration

```csharp
public CapsuleGeometry(float radius,
float halfLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| radius | The radius of the capsule's end caps. |
| halfLength | The distance from the center of the capsule to the center of the end point sphere. |

### Description

Create a capsule shape with the provided parameters.

The capsule shape is made from a cylinder shape with 2 half-spheres at each end. Therefore, the total height of the capsule is `2 \* halfLength + 2 \* radius`.
