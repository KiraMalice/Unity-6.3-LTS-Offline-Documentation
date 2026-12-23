---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.RationalTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.RationalTime.html"
source_sha256: 4c90a3a81ccf3fd265e30b0e87ef6ea5caac1119ac86579e0dd808632584d92d
---

# RationalTime

struct in
Unity.IntegerTime

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Data type that represents time as an integer count of a rational number.

### Properties

| Property | Description |
| --- | --- |
| [Count](Unity.IntegerTime.RationalTime.Count.md) | Returns the number of ticks. |
| [Ticks](Unity.IntegerTime.RationalTime.Ticks.md) | Returns the number of ticks per second. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromDouble](Unity.IntegerTime.RationalTime.FromDouble.md) | Converts a floating point number into a RationalTime with an explicit rate. |

### Operators

| Operator | Description |
| --- | --- |
| [DiscreteTime](Unity.IntegerTime.RationalTime-operator_DiscreteTime.md) | Converts a RationalTime to DiscreteTime representation. If the rate denominator is 1 and the DiscreteTime.TicksPerSecond is a multiple of the numerator, this conversion is lossless. |
