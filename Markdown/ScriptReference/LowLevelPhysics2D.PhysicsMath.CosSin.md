---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.CosSin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.CosSin.html"
source_sha256: cc2a44f70c30fe335761a92530417f6a482fa05cb3895d0bc1147c47c1893af8
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).CosSin

## Declaration

```csharp
public static void CosSin(float angle,
out float cosine,
out float sine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The angle to calculate, in radians. |
| cosine | The Cosine of the specified angle. |
| sine | The Sine of the specified angle. |

### Description

Calculate both the Cosine and Sine of the specified angle.

---

## Declaration

```csharp
public static Vector2 CosSin(float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The angle to calculate, in radians. |

### Returns

**Vector2**
A 2D vector where X is the Cosine and Y is the Sine of the specified angle.

### Description

Calculate both the Cosine and Sine of the specified angle.
