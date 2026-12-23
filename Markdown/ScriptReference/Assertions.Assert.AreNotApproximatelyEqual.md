---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.AreNotApproximatelyEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.AreNotApproximatelyEqual.html"
source_sha256: ae8629bf78cc8466bc42eb334c27d5342cab66b70d1c1288f7842499d662de31
---

# [Assert](Assertions.Assert.md).AreNotApproximatelyEqual

## Declaration

```csharp
public static void AreNotApproximatelyEqual(float expected,
float actual);
```

## Declaration

```csharp
public static void AreNotApproximatelyEqual(float expected,
float actual,
string message);
```

## Declaration

```csharp
public static void AreNotApproximatelyEqual(float expected,
float actual,
float tolerance);
```

## Declaration

```csharp
public static void AreNotApproximatelyEqual(float expected,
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

Asserts that the values are approximately not equal.

An absolute error check is used for approximate equality check (|a-b| < tolerance). Default tolerance is 0.00001f.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    Rigidbody rb;

    void Update()
    {
        // Make sure the rigidbody never stops.
        // AreNotApproximatelyEqual should be used for comparing floating point variables.
        // Unless specified, default error tolerance will be used.
        Assert.AreNotApproximatelyEqual(0.0f, rb.velocity.magnitude);
    }
}
```
