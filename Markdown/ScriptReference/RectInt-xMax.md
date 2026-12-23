---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-xMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-xMax.html"
source_sha256: cd9471193063a313091548a406313301ac7e99cd750250527c31fc226e617d50
---

# [RectInt](RectInt.md).xMax

## Declaration

```csharp
public int xMax;
```

### Description

The maximum x-coordinate value of the RectInt. This value is exclusive.

The [RectInt.width](RectInt-width.md) is the difference between `xMax` and [RectInt.xMin](RectInt-xMin.md). If you set an `xMax` less than the current [RectInt.xMin](RectInt-xMin.md), then [RectInt.width](RectInt-width.md) becomes negative. `xMax` and [RectInt.xMin](RectInt-xMin.md) values are normalized prior to being returned such that `xMin` is always the smallest of the two values and `xMax` the largest. For example, a `RectInt` `r` created as `RectInt r = new RectInt(0, 0, 10, 10);` and later assigned `r.xMax = -5` returns [RectInt.width](RectInt-width.md) of -5, [RectInt.xMin](RectInt-xMin.md) of -5, and `xMax` of 0. The `xMax` value is one greater than the largest x-coordinate contained in the `RectInt`. For example, a `RectInt` spanning x-coordinates 0–3 has an `xMax` of 4.
