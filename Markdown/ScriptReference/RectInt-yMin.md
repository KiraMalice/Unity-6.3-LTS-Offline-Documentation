---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-yMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-yMin.html"
source_sha256: aee91f56fc86b60ba91ac6a3af47d19bde84baced6314992171f7da7e72108a3
---

# [RectInt](RectInt.md).yMin

## Declaration

```csharp
public int yMin;
```

### Description

Show the minimum Y value of the `RectInt`.

Sets the minimum Y value of the [RectInt](RectInt.md). If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [RectInt](RectInt.md) is then adjusted based on the new minimum and maximum values.
