---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.AreNotEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.AreNotEqual.html"
source_sha256: 96219202a1f8cd1d9e1d616e7c6503f75aec53a18d99bcd934352b2dd0a7b1ee
---

# [Assert](Assertions.Assert.md).AreNotEqual

## Declaration

```csharp
public static void AreNotEqual(Object expected,
Object actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(sbyte expected,
sbyte actual);
```

## Declaration

```csharp
public static void AreNotEqual(sbyte expected,
sbyte actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(byte expected,
byte actual);
```

## Declaration

```csharp
public static void AreNotEqual(byte expected,
byte actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(char expected,
char actual);
```

## Declaration

```csharp
public static void AreNotEqual(char expected,
char actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(short expected,
short actual);
```

## Declaration

```csharp
public static void AreNotEqual(short expected,
short actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(ushort expected,
ushort actual);
```

## Declaration

```csharp
public static void AreNotEqual(ushort expected,
ushort actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(int expected,
int actual);
```

## Declaration

```csharp
public static void AreNotEqual(int expected,
int actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(uint expected,
uint actual);
```

## Declaration

```csharp
public static void AreNotEqual(uint expected,
uint actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(long expected,
long actual);
```

## Declaration

```csharp
public static void AreNotEqual(long expected,
long actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(ulong expected,
ulong actual);
```

## Declaration

```csharp
public static void AreNotEqual(ulong expected,
ulong actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(T expected,
T actual);
```

## Declaration

```csharp
public static void AreNotEqual(T expected,
T actual,
string message);
```

## Declaration

```csharp
public static void AreNotEqual(T expected,
T actual,
string message,
IEqualityComparer<T> comparer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expected | The assumed [Assert](Assertions.Assert.md) value. |
| actual | The exact [Assert](Assertions.Assert.md) value. |
| message | The string used to describe the [Assert](Assertions.Assert.md). |
| comparer | Method to compare `expected` and `actual` arguments have the same value. |

### Description

Assert that the values are not equal.

Show message when the `expected` and `actual` are equal.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        // Make sure the Game Object's layer is never set to 0
        Assert.AreNotEqual(0, gameObject.layer);
    }
}
```

Another example:

```csharp
using UnityEngine;
using UnityEngine.Assertions;

// Assert.AreEqual and Assert.AreNotEqual example
//
// Compare 32 to 32. AreNotEqual prints message.
// Compare 32 to 33. AreEqual prints message.

public class Example : MonoBehaviour
{
    void Start()
    {
        int expectedInt = 32;
        int actualInt = 32;

        // Do not show message (32 is equal to 32).
        Assert.AreEqual(expectedInt, actualInt, "AreEqual: " + expectedInt + " equals " + actualInt);

        // Show message (32 is equal to 32).
        Assert.AreNotEqual(expectedInt, actualInt, "AreNotEqual: " + expectedInt + " not equal to " + actualInt);

        actualInt = 33;

        // Show message (32 is not equal to 33).
        Assert.AreEqual(expectedInt, actualInt, "AreEqual: " + expectedInt + " equals " + actualInt);

        // Do not show message (32 is not equal to 33).
        Assert.AreNotEqual(expectedInt, actualInt, "AreNotEqual: " + expectedInt + " not equal to " + actualInt);
    }
}
```
