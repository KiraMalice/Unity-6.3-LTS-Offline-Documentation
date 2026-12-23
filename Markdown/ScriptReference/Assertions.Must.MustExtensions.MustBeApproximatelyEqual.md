---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustBeApproximatelyEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustBeApproximatelyEqual.html"
source_sha256: e9e9a1c39778bc064132dcb15d3018ba0c4ae49f966cef47d443b4d1418c77a0
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustBeApproximatelyEqual

## Declaration

```csharp
Obsolete 


public static void MustBeApproximatelyEqual(float actual,
float expected);
```

## Declaration

```csharp
Obsolete 


public static void MustBeApproximatelyEqual(float actual,
float expected,
string message);
```

## Declaration

```csharp
Obsolete 


public static void MustBeApproximatelyEqual(float actual,
float expected,
float tolerance);
```

## Declaration

```csharp
Obsolete 


public static void MustBeApproximatelyEqual(float actual,
float expected,
float tolerance,
string message);
```

### Description

An extension method for [Assert.AreApproximatelyEqual](Assertions.Assert.AreApproximatelyEqual.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        //Make sure the position of the GameObject is always in the center of the Scene.
        //MustBeApproximatelyEqual should be used for comparing floating point variables.
        //Unless specified, default error tolerance will be used.
        transform.position.x.MustBeApproximatelyEqual(0.0f);
        transform.position.y.MustBeApproximatelyEqual(0.0f);
        transform.position.z.MustBeApproximatelyEqual(0.0f);
    }
}
```
