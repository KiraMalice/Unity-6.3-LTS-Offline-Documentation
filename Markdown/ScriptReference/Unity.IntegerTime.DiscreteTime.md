---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.DiscreteTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.DiscreteTime.html"
source_sha256: 6d291254053d2afc388d241a16880a6f269e7e067add576a357ce95c7a5d01e7
---

# DiscreteTime

struct in
Unity.IntegerTime

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Data-type representing a discrete time value.

### Static Properties

| Property | Description |
| --- | --- |
| [MaxValue](Unity.IntegerTime.DiscreteTime.MaxValue.md) | The maximum representable time. |
| [MaxValueSeconds](Unity.IntegerTime.DiscreteTime.MaxValueSeconds.md) | The maximum representable time in seconds. |
| [MinValue](Unity.IntegerTime.DiscreteTime.MinValue.md) | The minimum representable time. |
| [MinValueSeconds](Unity.IntegerTime.DiscreteTime.MinValueSeconds.md) | The minimum representable time in seconds. |
| [Tick](Unity.IntegerTime.DiscreteTime.Tick.md) | The duration in seconds of a tick (the smallest representable unit of time). |
| [Zero](Unity.IntegerTime.DiscreteTime.Zero.md) | The zero value. |

### Properties

| Property | Description |
| --- | --- |
| [Value](Unity.IntegerTime.DiscreteTime.Value.md) | The underlying discrete time value, which represents the number of discrete ticks. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DiscreteTime](Unity.IntegerTime.DiscreteTime-ctor.md) | Constructs a discrete time from an existing discrete time. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToString](Unity.IntegerTime.DiscreteTime.ToString.md) | Returns a string representation of the time. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromTicks](Unity.IntegerTime.DiscreteTime.FromTicks.md) | Explicitly converts a tick value to a DiscreteTime value. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Unity.IntegerTime.DiscreteTime-operator_subtract.md) | Returns the substraction of two time values. |
| [operator !=](Unity.IntegerTime.DiscreteTime-operator_ne.md) | Returns whether two time values are different. |
| [operator \*](Unity.IntegerTime.DiscreteTime-operator_multiply.md) | Returns the multiplication of two time values. |
| [operator /](Unity.IntegerTime.DiscreteTime-operator_divide.md) | A time value divided by a floating point amount. |
| [operator +](Unity.IntegerTime.DiscreteTime-operator_add.md) | Returns the addition of two time values. |
| [operator <](Unity.IntegerTime.DiscreteTime-operator_lt.md) | Returns whether the left-hand time value is less than the right-hand one. |
| [operator ==](Unity.IntegerTime.DiscreteTime-operator_eq.md) | Returns true if the time is equal to a given time, false otherwise. |
| [operator >](Unity.IntegerTime.DiscreteTime-operator_gt.md) | Returns whether left-hand time value is greater than the right-hand one. |
| [RationalTime](Unity.IntegerTime.DiscreteTime-operator_DiscreteTime.md) | Converts a DiscreteTime to a RationalTime representation. This conversion is always lossless. |
| [Unknown operator](Unity.IntegerTime.DiscreteTime-operator_.md) | Returns whether the left-hand time value is less than or equal to the right-hand one. |
| [Unknown operator](Unity.IntegerTime.DiscreteTime-operator_.md) | Returns whether the left-hand time value is greater than or equal to the right-hand one. |
| [Unknown operator](Unity.IntegerTime.DiscreteTime-operator_.md) | Returns the modulus of two time values. |
