---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-yMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-yMax.html"
source_sha256: 3f82fa48c53bf2af1f7d9d4489948a5a22d49974f46dbccfeb4cd0f2894571e3
---

# [RectInt](RectInt.md).yMax

## Declaration

```csharp
public int yMax;
```

### Description

Shows the maximum Y value of the `RectInt`.

Sets the maximum Y value of [RectInt](RectInt.md). If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [RectInt](RectInt.md) is then adjusted based on the new minimum and maximum values.
