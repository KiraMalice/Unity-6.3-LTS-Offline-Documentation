---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.FloatToHalf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.FloatToHalf.html"
source_sha256: a7e6fee892af73c015e285e1d328e7f5cfa00257ea545f10c3b29670a44a4b27
---

# [Mathf](Mathf.md).FloatToHalf

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static ushort FloatToHalf(float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| val | The floating point value to convert. |

### Returns

**ushort**
The converted half-precision float, stored in a 16-bit unsigned integer.

### Description

Encode a floating point value into a 16-bit representation.

Converting a floating point value to a half causes it to lose precision and also reduces the maximum range of values it can represent. The new range is from -65,504 and 65,504. For more information on 16-bit floating-point numbers, and for information on how precision changes over the range of values, see [Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format).  
  
If the converted floating point value falls exactly between two half-precision values, this method rounds it to the value furthest from zero (Round away from zero tie-break rule). This selects the value closer to positive or negative infinity, depending on the sign.  
  
You should only use the returned ushort as a storage format. If you want to perform mathematical operations on it, first convert it back to a float with [Mathf.HalfToFloat](Mathf.HalfToFloat.md).
