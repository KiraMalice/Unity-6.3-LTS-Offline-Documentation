---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-gravityScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-gravityScale.html"
source_sha256: c50c0e4b7933e7028a7828b2e66c81864c0b1d6d7a712d797093e30f404db807
---

# [Rigidbody2D](Rigidbody2D.md).gravityScale

## Declaration

```csharp
public float gravityScale;
```

### Description

The degree to which this object is affected by gravity.

In 2D physics, the gravity is a global setting in the Physics2D class but you can also control the proportion of that gravity applied to each object individually using *gravityScale*. For example, it may be easier to implement a flying character by turning off its gravity rather than simulating the forces that keep it aloft.  
  
Additional resources: [Physics2D.gravity](Physics2D-gravity.md).
