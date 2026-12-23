---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustNotBeApproximatelyEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustNotBeApproximatelyEqual.html"
source_sha256: 4abbe28928a4ea514146e8e0dcbb8e660b1752e8acc4be3e00c70086acebdfd0
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustNotBeApproximatelyEqual

## Declaration

```csharp
Obsolete 


public static void MustNotBeApproximatelyEqual(float actual,
float expected);
```

## Declaration

```csharp
Obsolete 


public static void MustNotBeApproximatelyEqual(float actual,
float expected,
string message);
```

## Declaration

```csharp
Obsolete 


public static void MustNotBeApproximatelyEqual(float actual,
float expected,
float tolerance);
```

## Declaration

```csharp
Obsolete 


public static void MustNotBeApproximatelyEqual(float actual,
float expected,
float tolerance,
string message);
```

### Description

An extension method for [Assert.AreNotApproximatelyEqual](Assertions.Assert.AreNotApproximatelyEqual.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    Rigidbody rb;
    void Update()
    {
        //Make sure the rigidbody never stops.
        //AreNotApproximatelyEqual should be used for comparing floating point variables.
        //Unless specified, default error tolerance will be used.
        rb.velocity.magnitude.MustNotBeApproximatelyEqual(0.0f);
    }
}
```
