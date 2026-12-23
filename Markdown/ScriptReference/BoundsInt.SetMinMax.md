---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt.SetMinMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt.SetMinMax.html"
source_sha256: 66171a9db9766b5f0bedd1d2b6beedea2cf683c4f35e5ab15d83e4e6f0335c27
---

# [BoundsInt](BoundsInt.md).SetMinMax

## Declaration

```csharp
public void SetMinMax(Vector3Int minPosition,
Vector3Int maxPosition);
```

### Description

Sets the bounds to the `min` and `max` value of the box.

Use this function to set both the minimum and maximum value of the [BoundsInt](BoundsInt.md) at the same time, faster than setting the values separately.  
  
This function resolves for the minimum value first, then for the maximum value. When the function resolves for the minimum value, if you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value.  
  
However when the function resolves for the maximum value, it only compares the original entered maximum value against the resolved minimum value, and ignores the new maximum value. If you entered a maximum value that is less than the resolved minimum value, then the entered value becomes the new minimum value and the resolved minimum value becomes the new maximum value.  
  
The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the final resolved minimum and maximum values.
