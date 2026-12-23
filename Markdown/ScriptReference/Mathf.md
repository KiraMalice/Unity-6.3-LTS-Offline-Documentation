---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.html"
source_sha256: f09574b5fc2ab0a65dc3f72736c79b2af8c9cbd8801eb33ce767949077a84ace
---

# Mathf

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp

```

### Description

A collection of common math functions.

### Static Properties

| Property | Description |
| --- | --- |
| [Deg2Rad](Mathf.Deg2Rad.md) | Degrees-to-radians conversion constant (Read Only). |
| [Epsilon](Mathf.Epsilon.md) | The smallest positive non-zero value that a float can represent. |
| [Infinity](Mathf.Infinity.md) | A representation of positive infinity (Read Only). |
| [NegativeInfinity](Mathf.NegativeInfinity.md) | A representation of negative infinity (Read Only). |
| [PI](Mathf.PI.md) | The well-known 3.14159265358979... value (Read Only). |
| [Rad2Deg](Mathf.Rad2Deg.md) | Radians-to-degrees conversion constant (Read Only). |

### Static Methods

| Method | Description |
| --- | --- |
| [Abs](Mathf.Abs.md) | Returns the absolute value of f. |
| [Acos](Mathf.Acos.md) | Returns the arc-cosine of f - the angle in radians whose cosine is f. |
| [Approximately](Mathf.Approximately.md) | Compares two floating point values and returns true if they are similar. |
| [Asin](Mathf.Asin.md) | Returns the arc-sine of f - the angle in radians whose sine is f. |
| [Atan](Mathf.Atan.md) | Returns the arc-tangent of f - the angle in radians whose tangent is f. |
| [Atan2](Mathf.Atan2.md) | Returns the angle in radians whose Tan is y/x. |
| [Ceil](Mathf.Ceil.md) | Returns the smallest integer number greater than or equal to f. |
| [CeilToInt](Mathf.CeilToInt.md) | Returns the smallest integer number (cast as int) greater than or equal to f. |
| [Clamp](Mathf.Clamp.md) | Clamps the given value between the given minimum float and maximum float values. Returns the given value if it is within the minimum and maximum range. |
| [Clamp01](Mathf.Clamp01.md) | Clamps value between 0 and 1 and returns value. |
| [ClosestPowerOfTwo](Mathf.ClosestPowerOfTwo.md) | Returns the closest power of two value. |
| [CorrelatedColorTemperatureToRGB](Mathf.CorrelatedColorTemperatureToRGB.md) | Convert a color temperature in Kelvin to RGB color. |
| [Cos](Mathf.Cos.md) | Returns the cosine for the input angle f. |
| [DeltaAngle](Mathf.DeltaAngle.md) | Calculates the shortest difference between two angles. |
| [Exp](Mathf.Exp.md) | Returns the result of raising euler's number (e) to the power power. |
| [FloatToHalf](Mathf.FloatToHalf.md) | Encode a floating point value into a 16-bit representation. |
| [Floor](Mathf.Floor.md) | Returns the greatest integer number smaller than or equal to f. |
| [FloorToInt](Mathf.FloorToInt.md) | Returns the greatest integer number (cast as int) smaller than or equal to f. |
| [GammaToLinearSpace](Mathf.GammaToLinearSpace.md) | Converts the given value from gamma (sRGB) to linear color space. |
| [HalfToFloat](Mathf.HalfToFloat.md) | Convert a half precision float to a 32-bit floating point value. |
| [InverseLerp](Mathf.InverseLerp.md) | Determines where a value lies between two points. |
| [IsPowerOfTwo](Mathf.IsPowerOfTwo.md) | Returns true if the value is power of two. |
| [Lerp](Mathf.Lerp.md) | Linearly interpolates between a and b by t. |
| [LerpAngle](Mathf.LerpAngle.md) | Same as Lerp but makes sure the values interpolate correctly when they wrap around 360 degrees. |
| [LerpUnclamped](Mathf.LerpUnclamped.md) | Linearly interpolates between a and b by t with no limit to t. |
| [LinearToGammaSpace](Mathf.LinearToGammaSpace.md) | Converts the given value from linear to gamma (sRGB) color space. |
| [Log](Mathf.Log.md) | Returns the logarithm of a specified number in a specified base. |
| [Log10](Mathf.Log10.md) | Returns the base 10 logarithm of a specified number. |
| [Max](Mathf.Max.md) | Returns the maximum of two or more values. |
| [Min](Mathf.Min.md) | Returns the minimum of two or more values. |
| [MoveTowards](Mathf.MoveTowards.md) | Moves a value current towards target. |
| [MoveTowardsAngle](Mathf.MoveTowardsAngle.md) | Same as MoveTowards but makes sure the values interpolate correctly when they wrap around 360 degrees. |
| [NextPowerOfTwo](Mathf.NextPowerOfTwo.md) | Returns the next power of two that is equal to, or greater than, the argument. |
| [PerlinNoise](Mathf.PerlinNoise.md) | Generate 2D Perlin noise. |
| [PerlinNoise1D](Mathf.PerlinNoise1D.md) | Generates a 1D pseudo-random pattern of float values across a 2D plane. |
| [PingPong](Mathf.PingPong.md) | PingPong returns a value that increments and decrements between zero and the length. It follows the triangle wave formula where the bottom is set to zero and the peak is set to length. |
| [Pow](Mathf.Pow.md) | Returns the result of raising f to the power p. |
| [Repeat](Mathf.Repeat.md) | Loops the value t, so that it is never larger than length and never smaller than 0. |
| [Round](Mathf.Round.md) | Returns f rounded to the nearest integer number. |
| [RoundToInt](Mathf.RoundToInt.md) | Returns f rounded to the nearest integer number (cast as int). |
| [Sign](Mathf.Sign.md) | Returns the mathematical sign of f. |
| [Sin](Mathf.Sin.md) | Returns the sine for the input angle f. |
| [SmoothDamp](Mathf.SmoothDamp.md) | Gradually moves the current value towards a target value, over a specified time and at a specified velocity. |
| [SmoothDampAngle](Mathf.SmoothDampAngle.md) | Gradually changes an angle given in degrees towards a desired goal angle over time. |
| [SmoothStep](Mathf.SmoothStep.md) | Interpolates between from and to with smoothing at the limits. |
| [Sqrt](Mathf.Sqrt.md) | Returns square root of f (real number whose square equals f). |
| [Tan](Mathf.Tan.md) | Returns the tangent of angle f in radians. |
