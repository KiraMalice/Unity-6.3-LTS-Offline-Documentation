---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.AreApproximatelyEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.AreApproximatelyEqual.html"
source_sha256: 05c3a280c98d98c010188395a515a94f0428f90e0232920c47e6289f12a4efa4
---

# [Assert](Assertions.Assert.md).AreApproximatelyEqual

## Declaration

```csharp
public static void AreApproximatelyEqual(float expected,
float actual);
```

## Declaration

```csharp
public static void AreApproximatelyEqual(float expected,
float actual,
string message);
```

## Declaration

```csharp
public static void AreApproximatelyEqual(float expected,
float actual,
float tolerance);
```

## Declaration

```csharp
public static void AreApproximatelyEqual(float expected,
float actual,
float tolerance,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tolerance | Tolerance of approximation. |
| expected | The assumed [Assert](Assertions.Assert.md) value. |
| actual | The exact [Assert](Assertions.Assert.md) value. |
| message | The string used to describe the [Assert](Assertions.Assert.md). |

### Description

Assert the values are approximately equal.

An absolute error check is used for approximate equality check (|a-b| < /tolerance/). Default `tolerance` is 0.00001f.  
  
Note: Every time you call the method with tolerance specified, a new instance of [FloatComparer](Assertions.Comparers.FloatComparer.md) is created. For performance reasons you might want to instance your own comparer and pass it to the [AreApproximatelyEqual](Assertions.Assert.AreApproximatelyEqual.md) method. If the tolerance is not specifies, a default comparer is used and the issue does not occur.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        // Make sure the position of the GameObject is always in the center of the Scene.
        // AreApproximatelyEqual should be used for comparing floating point variables.
        // Unless specified, default error tolerance will be used.
        Assert.AreApproximatelyEqual(0.0f, transform.position.x);
        Assert.AreApproximatelyEqual(0.0f, transform.position.y);
        Assert.AreApproximatelyEqual(0.0f, transform.position.z);
    }
}
```
