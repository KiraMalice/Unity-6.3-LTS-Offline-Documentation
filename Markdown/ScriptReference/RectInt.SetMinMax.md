---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt.SetMinMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt.SetMinMax.html"
source_sha256: 0855a99546a9d93e0beed55bb82f2c5b4d3cc7c010e50e22777615c9b2476ac0
---

# [RectInt](RectInt.md).SetMinMax

## Declaration

```csharp
public void SetMinMax(Vector2Int minPosition,
Vector2Int maxPosition);
```

### Description

Sets the bounds to the `min` and `max` value of the rect.

Use this function to set both the minimum and maximum value of the [RectInt](RectInt.md) at the same time, faster than setting the values separately.  
  
This function resolves for the minimum value first, then for the maximum value. When the function resolves for the minimum value, if you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value.  
  
However when the function resolves for the maximum value, it only compares the original entered maximum value against the resolved minimum value, and ignores the new maximum value. If you entered a maximum value that is less than the resolved minimum value, then the entered value becomes the new minimum value and the resolved minimum value becomes the new maximum value.  
  
The position and size of the [RectInt](RectInt.md) is then adjusted based on the final resolved minimum and maximum values.
